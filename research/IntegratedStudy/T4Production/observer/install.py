"""Install the read-only observer in the current Mac login domain."""
import os
from pathlib import Path
import plistlib
import shutil
import subprocess

label="org.informationefficientcontrol.t4-reporting"
dest=Path.home()/"Library/Application Support/InformationEfficientControl/Reporting"
agent=Path.home()/"Library/LaunchAgents"/(label+".plist")
domain=f"gui/{os.getuid()}"
os.umask(0o077)
dest.mkdir(parents=True,exist_ok=True)
agent.parent.mkdir(parents=True,exist_ok=True)
for name in ("rolling.py","schedule.json","report.py"):
    path=dest/name
    tmp=path.with_suffix(".installing")
    shutil.copyfile(Path(__file__).with_name(name),tmp)
    os.replace(tmp,path)
spec=dict(Label=label,ProgramArguments=["/usr/bin/python3","-B",str(dest/"report.py"),"--desktop-alerts"],
          StartInterval=120,RunAtLoad=True,ProcessType="Background",
          StandardErrorPath=str(dest/"observer-errors.log"),EnvironmentVariables=dict(PATH="/opt/homebrew/bin:/usr/bin:/bin"))
if agent.exists() and plistlib.loads(agent.read_bytes())!=spec:
    raise SystemExit("An unrelated or changed service already uses this label. Inspect before replacing.")
tmp=agent.with_suffix(".installing")
tmp.write_bytes(plistlib.dumps(spec))
os.replace(tmp,agent)
loaded=subprocess.run(["/bin/launchctl","print",domain+"/"+label],capture_output=True).returncode==0
if not loaded:
    subprocess.run(["/bin/launchctl","bootstrap",domain,str(agent)],check=True)
else:
    subprocess.run(["/bin/launchctl","kickstart",domain+"/"+label],check=True)
print("Installed",agent)
