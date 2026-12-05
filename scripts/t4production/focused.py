"""Outcome-independent definition of the approved post-launch primary schedule."""
import hashlib

REPEATED = {16027, 7760, 13091, 10617}
PRIMARY_SIZE = 1656


def primary(job):
    if job.get("policy") not in ("FN", "FE"):
        return True
    return job["seed"] == 9000 or (job["seed"] == 9001 and job["episode"] in REPEATED)


def primary_digest(jobs):
    ids = [job["id"] for job in jobs if primary(job)]
    if len(ids) != PRIMARY_SIZE:
        raise ValueError("Unexpected focused schedule size")
    return hashlib.sha256(("\n".join(ids) + "\n").encode()).hexdigest()
