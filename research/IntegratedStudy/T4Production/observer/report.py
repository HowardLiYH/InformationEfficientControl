"""Read-only GitHub observer. No Colab connection, workflow dispatch, Git writes or experiments."""
import argparse
import hashlib
import base64
from collections import Counter
from datetime import datetime, timezone
import fcntl
import json
import os
from pathlib import Path
import re
import subprocess
import sys
import time
import rolling

REPO = "HowardLiYH/InformationEfficientControl"
BASE = "results/ColabProduction"
REPORTING_DIR = Path.home() / "Library/Application Support/InformationEfficientControl/Reporting"
GH = "/opt/homebrew/bin/gh"
HISTORICAL_BYTES = 160 * 1024**2
SPEC = json.loads(Path(__file__).with_name("schedule.json").read_text())


def execution_spec(state):
    if not state.get("focused"):
        return SPEC
    omitted = set(SPEC["focused_excluded"]) - set(state["focused_supplemental"])
    return dict(SPEC, jobs=[r for r in SPEC["jobs"] if r[0] not in omitted])


def atomic(path, text):
    tmp = path.with_suffix(".new")
    tmp.write_text(text)
    os.replace(tmp, path)


def api(path, raw=False):
    args = [GH, "api", "--hostname", "github.com"]
    if raw:
        args.extend(["-H", "Accept: application/vnd.github.raw+json"])
    call = subprocess.run(args + ["repos/" + REPO + "/" + path], text=True,
                          capture_output=True, timeout=25, env=dict(os.environ, GH_PROMPT_DISABLED="1"))
    if call.returncode:
        # Keep provider diagnostics useful without storing tokens or request headers.
        code = re.search(r"HTTP (\d{3})", call.stderr)
        raise RuntimeError("GitHub returned HTTP " + code[1] if code else "GitHub CLI could not read the private repository")
    return json.loads(call.stdout)


def remote(cache):
    head, = api("commits?sha=main&path=" + BASE + "/state.json&per_page=1")
    sha = head["sha"]
    if not re.fullmatch("[0-9a-f]{40}", sha):
        raise ValueError("Invalid GitHub commit identifier")
    if sha == cache.get("sha"):
        return cache
    def get(name):
        return api("contents/" + BASE + "/" + name + "?ref=" + sha, raw=True)
    s = get("state.json")
    n = s["completed"]
    if s.get("focused"):
        record = get("focused-amendment.json")
        serialized = (json.dumps(record,sort_keys=True,separators=(",",":"))+"\n").encode()
        if (hashlib.sha256(serialized).hexdigest()!=s["focused"]
                or set(record["excluded"])!=set(SPEC["focused_excluded"])
                or record["primary_sha256"]!=SPEC["focused_primary_sha256"]
                or any(s["receipts"].get(k)!=v for k,v in record["supplemental"].items())
                or s["primary_completed"]!=n-len(record["supplemental"])):
            raise ValueError("Focused amendment and receipt counts disagree")
        s["focused_supplemental"]=list(record["supplemental"])
        s["focused_partial"]=list(record["partial"])
        s["focused_unstarted"]=len(record["unstarted"])
    spec=execution_spec(s)
    if (s["manifest"] != SPEC["manifest"] or type(n) is not int or not 0 <= n <= len(spec["jobs"])
        or set(s["receipts"]) != {j[0] for j in spec["jobs"][:n]}):
        raise ValueError("Remote completion prefix or frozen manifest failed verification")
    for field in ("wall","gpu","cpu","units","last_meter"):
        if not 0 <= s[field] < 1e13:
            raise ValueError("Invalid ledger field " + field)
    owner = s.get("owner")
    session = cache.get("session") if owner and owner == cache.get("s",{}).get("owner") else None
    if owner and not session:
        if not re.fullmatch("[a-f0-9-]{36}",owner):
            raise ValueError("Invalid owner identifier")
        session = get("sessions/" + owner + ".json")
        if session["owner"] != owner or session["vm"] != s["vm"]:
            raise ValueError("Session and ledger disagree")
    s.pop("active_files",None)
    s.pop("receipts")
    s.pop("retained_inputs",None)
    return dict(sha=sha, s=s, session=session, message=head["commit"]["message"].splitlines()[0],
                date=head["commit"]["committer"]["date"])


def verify_checkpoint(snapshot):
    """Rehash remote bytes at one immutable revision; never deserialize scientific state."""
    sha = snapshot["sha"]
    root = "contents/" + BASE + "/"
    state = api(root+"state.json?ref="+sha, raw=True)
    selected = {p:h for p,h in state["active_files"].items() if p.endswith(".pkl")}
    n = state["completed"]
    if n:
        job_id = execution_spec(snapshot["s"])["jobs"][n-1][0]
        selected["tasks/"+job_id+"/DONE.json"] = state["receipts"][job_id]
    if state.get("audit_complete"):
        selected["final-audit/verified.json"] = state["audit_complete"]
    for name, expected in selected.items():
        if not re.fullmatch(r"[A-Za-z0-9_./-]+", name) or ".." in name.split("/"):
            raise ValueError("Unexpected checkpoint path")
        item=api(root+name+"?ref="+sha)
        if item.get("encoding")!="base64":
            item=api("git/blobs/"+item["sha"])
        if item.get("encoding")!="base64":
            raise ValueError("Unavailable binary receipt: "+name)
        data=base64.b64decode("".join(item["content"].split()),validate=True)
        if len(data)!=item["size"] or hashlib.sha256(data).hexdigest()!=expected:
            raise ValueError("Checkpoint digest mismatch: "+name)
    message=f"Verified {len(selected)} active recovery journals / completion markers by SHA-256 at this commit."
    job=state.get("reserved_job")
    if job and snapshot["message"].startswith("T4 production: physical iteration") and re.fullmatch(r"[A-Za-z0-9-]+",job):
        proc=subprocess.run([GH,"api","--hostname","github.com","-H","Accept: application/vnd.github.raw+json",
                             "repos/"+REPO+"/"+root+"accounting/"+job+".jsonl?ref="+sha],
                            capture_output=True,timeout=25,check=True)
        cursor=json.loads(proc.stdout.splitlines()[-1]).get("physical_cursor")
        if cursor:
            message+=f" Physical checkpoint: {cursor['query']}, completed CEM iterations {cursor['next_iteration']}/30."
    return message


def stamp(t):
    return datetime.fromtimestamp(t,timezone.utc).astimezone().strftime("%Y-%m-%d %H:%M:%S %Z")


def summarize(snapshot, previous, now, read_error=None, sample=None):
    problems = {}
    rows = []
    if read_error:
        problems["observer"] = "Reporting access failed (" + read_error + "). Worker status and sync are unverified."
    if not snapshot:
        return ["No verified checkpoint is available to this observer."], problems
    s = snapshot["s"]
    n = s["completed"]
    spec = execution_spec(s)
    jobs = spec["jobs"]
    rem = jobs[n:]
    sample = sample or {}
    wall_eta = rolling.estimate(spec,sample,n,"wall_seconds")
    cpu_eta = rolling.estimate(spec,sample,n,"cpu_seconds")
    age = max(0, now-s["last_meter"])
    owner = s.get("owner")
    session = snapshot.get("session") or {}
    job = s.get("reserved_job")
    finished = bool(s.get("audit_complete")) and not owner
    auditing = n == len(jobs) and not finished
    setup = not job and not auditing and bool(owner)
    physical = bool(rem and rem[0][1].startswith(("FN ","FE ")))
    slow = physical or setup or auditing
    # Physical queries publish every five iterations. The underlying foreground
    # worker also has an eight-minute maximum segment. Allow publication latency.
    grace = 600 if slow else 300
    if owner and age > grace and not read_error:
        problems["silent"] = (f"No new GitHub ledger receipt for {age/60:.1f} min "
                              f"(allowance {grace//60} min). Check Colab session and cell output for termination or a failed push.")
    if not owner and not finished:
        problems["stopped"] = "Worker released before the endpoint: " + str(s.get("stop") or "reason unavailable")
    if s.get("stop") and not owner and not finished and "resource" in s["stop"].lower():
        problems["limit"] = "Dispatcher recorded a resource stop."
    if job and rem and job != rem[0][0]:
        problems["schedule"] = "Job reservation disagrees with the frozen manifest cursor."
    if previous and not read_error:
        old = previous["s"]
        if any(s[f]+1e-6 < old[f] for f in ("completed","cpu","gpu","units","wall")):
            problems["ledger"] = "A cumulative counter decreased across verified commits."
        dt = s["wall"]-old["wall"]
        if owner and owner == old.get("owner") and dt >= 30 and (s["units"]-old["units"])*3600/dt > 1.55:
            problems["rate"] = "Ledger unit growth exceeds the declared 1.50-unit/hour accounting rate."
    storage = sum(s.get(k,0) for k in ("retained_bytes","overhead_bytes","active_bytes"))+HISTORICAL_BYTES
    cpu_hours = s["cpu"]/3600
    units = s["units"]
    if units>=153 or (units + 1.5*wall_eta > 170 and not finished):
        problems["units"] = "Unit use or projected total approaches the 170-unit allowance."
    if cpu_hours>= (177 if auditing else 153) or (rem and cpu_hours+cpu_eta>170):
        problems["cpu"] = "CPU use or projected production total approaches the protected resource limit."
    if storage>=0.9*4*1024**3:
        problems["storage"] = "Accounted evidence exceeds 90% of the 4 GiB retained-data budget."
    if rem and job and s.get("reservation_policy") != "renewable-checkpoint-v2" and s.get("job_cpu",0) > 0.9*rem[0][2]:
        problems["job_cpu"] = "Current job has used over 90% of its CPU reservation."
    if finished:
        status = "Complete, audit verified, owner released"
    elif read_error or (owner and age>grace):
        status = "Last recorded owner; current runtime unconfirmed"
    elif not owner:
        status = "Worker released"
    else:
        status = "T4 worker publishing checkpoints"
    current = job if owner and job else (
        "final archive audit" if auditing else "session setup / between reservations" if owner else "none")
    if s.get("focused"):
        primary=s["primary_completed"]
        rows.append(f"**{primary:,} / 1,656 primary T4 jobs complete** ({primary/1656:.1%}). Current reservation: {current}.")
        rows.append(f"Original 1,704-job declaration. Supplemental completed: {len(s['focused_supplemental'])}; "
                    f"archived partial: {len(s['focused_partial'])}; omitted unstarted: {s['focused_unstarted']}.")
    else:
        rows.append(f"**{n:,} / {len(jobs):,} T4 jobs complete** ({n/len(jobs):.1%}). Current reservation: {current}.")
    rows.append(f"{status}. Last recorded VM: {s.get('vm','unknown')[:12]}. Receipt age: {age/60:.1f} min.")
    if session:
        rows.append(f"Runtime allocated {stamp(session['allocation_start'])}. Elapsed through the receipt: "
                    f"{max(0,s['last_meter']-session['allocation_start'])/3600:.2f} h.")
    rows.append(f"Cumulative scientific CPU: {cpu_hours:.3f} / 180 h, including the historical ledger. "
                f"T4 production totals: {s['gpu']/3600:.3f} CUDA-stream h and {s['wall']/3600:.3f} wall h.")
    rows.append(f"Colab production consumption: {units:.3f} / 170 existing units, a ledger upper estimate at "
                "1.50 units/h. The provider previously displayed approximately 1.32 units/h; actual billing is not in the ledger.")
    rows.append(f"Remaining authorized Colab allowance: {max(0,170-units):.3f} units.")
    if rem and job and s.get("reservation_policy")=="renewable-checkpoint-v2" and s.get("job_cpu",0)>=rem[0][2]:
        rows.append(f"Job CPU {s['job_cpu']:.1f} s has reached its {rem[0][2]} s forecast. Verified progress renews bounded slices.")
    if rem:
        projected=units+1.5*wall_eta
        trial=0. if s.get("d0_smt_turnover_v1") else .60
        overhead_hours=(170-projected-trial)/1.5
        rows.append(f"Estimated remaining T4 work: {wall_eta:.1f} active h and {cpu_eta:.1f} CPU h. "
                    f"FN/FE seconds per query use receipts through {sample.get('sha',SPEC['timing_sample'])[:12]}. Other family weights and expected query counts retain their original assumptions.")
        rows.append(f"Projected ledger total {projected:.2f} / 170 units before future turnover, reconnect and audit charges. "
                    f"After allowing {trial:.2f} further development units, headroom is {overhead_hours:.2f} allocated hours at 1.50 units/h. "
                    f"Scenarios: one aggregate reconnect hour plus one audit hour yields {projected+trial+3:.2f} units; "
                    f"one reconnect hour plus ten audit hours yields {projected+trial+16.5:.2f}. The protected ten CPU hours do not specify audit wall time.")
        if overhead_hours<2:
            problems["overhead"]="Forecast leaves under two allocated hours for reconnects and audit."
    else:
        rows.append("Estimated remaining scientific jobs: 0 h. " + ("Audit complete." if finished else "Final audit/release time is unestimated."))
    rows.append(f"Verified GitHub checkpoint: [{snapshot['sha'][:12]}](https://github.com/{REPO}/commit/{snapshot['sha']}) "
                f"at {snapshot['date']} — {snapshot['message']}.")
    return rows, problems


def notify(message):
    # Pass text as argv, never as executable AppleScript.
    program = 'on run xs\ndisplay notification (item 1 of xs) with title "IEC T4 campaign"\nend run'
    try:
        subprocess.run(["/usr/bin/osascript","-e",program,"--",message[:400]],capture_output=True,timeout=8,check=True)
    except (OSError,subprocess.SubprocessError) as exc:
        print("macOS notification delivery unconfirmed:",type(exc).__name__,file=sys.stderr)


def poll(folder, desktop=False, verify=False):
    folder.mkdir(parents=True,exist_ok=True)
    with (folder/"report.lock").open("a") as lock:
        fcntl.flock(lock,fcntl.LOCK_EX)
        statefile=folder/"observer.json"
        saved=json.loads(statefile.read_text()) if statefile.exists() else {}
        old=saved.get("snapshot",{})
        now=time.time()
        error=None
        try:
            snapshot=remote(old)
        except (OSError,RuntimeError,ValueError,KeyError,subprocess.SubprocessError) as exc:
            snapshot=old
            error=str(exc)
        sample=saved.get("timing",{})
        timing_error=None
        if snapshot and not error and (not sample or verify or now-sample.get("checked",0)>=3600):
            try:
                sample=rolling.update(sample,snapshot,execution_spec(snapshot["s"]),GH,REPO)
                sample["checked"]=now
            except (OSError,KeyError,ValueError,subprocess.SubprocessError) as exc:
                timing_error="Timing refresh failed; last available rates retained: "+type(exc).__name__
        rows,alerts=summarize(snapshot,old,now,error,sample)
        if timing_error:
            alerts["timing"]=timing_error
        if verify and snapshot and not error:
            try:
                rows.append(verify_checkpoint(snapshot))
            except (ValueError,RuntimeError,OSError,subprocess.SubprocessError,KeyError) as exc:
                alerts["integrity_check"]="Independent checkpoint verification failed: "+str(exc)
        elif "integrity_check" in saved.get("alerts",{}):
            alerts["integrity_check"]=saved["alerts"]["integrity_check"]
        oldkeys=set(saved.get("alerts",{}))
        changed=set(alerts)!=oldkeys
        report="## IEC T4 campaign · "+stamp(now)+"\n\n"+"\n\n".join(rows)+"\n\n"
        report+=("Alerts: "+" ".join(alerts.values()) if alerts else "Health: no anomaly detected from published receipts.")+"\n"
        atomic(folder/"latest.md",report)
        hour=datetime.fromtimestamp(now,timezone.utc).strftime("%Y-%m-%dT%H")
        history=folder/"hourly"
        history.mkdir(exist_ok=True)
        first=not (history/(hour+".md")).exists()
        if first:
            atomic(history/(hour+".md"),report)
        if changed:
            message="; ".join(alerts[k] for k in sorted(set(alerts)-oldkeys)) or "Previously flagged conditions cleared."
            with (folder/"alerts.jsonl").open("a") as f:
                f.write(json.dumps(dict(time=stamp(now),message=message,active=sorted(alerts),sha=snapshot.get("sha")))+"\n")
            if desktop:notify(message)
        atomic(statefile,json.dumps(dict(snapshot=snapshot,timing=sample,alerts=alerts,poll=now))+"\n")
        return report


if __name__=="__main__":
    os.umask(0o077)
    parser=argparse.ArgumentParser()
    parser.add_argument("--desktop-alerts",action="store_true")
    parser.add_argument("--data",type=Path,default=REPORTING_DIR/"reports")
    parser.add_argument("--verify-checkpoint",action="store_true")
    args=parser.parse_args()
    print(poll(args.data,args.desktop_alerts,args.verify_checkpoint),end="")
