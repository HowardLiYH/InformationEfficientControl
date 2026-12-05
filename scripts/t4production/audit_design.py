"""Check the executable restriction independently against the original design metadata."""
from collections import Counter
import json
from ledger import MANIFEST, ROOT, read
from focused import primary, primary_digest
from dispatch import dependency_ids


def audit():
    jobs = read(ROOT / MANIFEST)["jobs"]
    plan = read((ROOT / MANIFEST).with_name("PREDECLARATION.json"))
    fe = [s["episode_id"] for s in plan["physics_ngc"]["evaluation"]]
    fn = [s["episode_id"] for s in plan["physics_native"]["evaluation"]]
    repeats = fe[1::2]
    kept = [j for j in jobs if primary(j)]
    physical = [j for j in kept if j.get("policy") in ("FN","FE")]
    expected = {(p,i,9000) for p,ids in (("FN",fn),("FE",fe)) for i in ids}
    expected.update((p,i,9001) for p in ("FN","FE") for i in repeats)
    assert {(j["policy"],j["episode"],j["seed"]) for j in physical} == expected
    assert all(j["labels"] == ["U","G"] for j in physical)
    assert Counter(j["policy"] for j in physical) == {"FN":20,"FE":12}
    known = set()
    for j in kept:
        assert set(dependency_ids(j)) <= known
        known.add(j["id"])
    evals = [r["episode_id"] for r in plan["continuation_evaluation"]]
    dev = [r["episode_id"] for r in plan["continuation_development"]]
    main = [r["episode_id"] for r in plan["main_sources"]]
    assert (len(set(main)),len(set(evals)),len(set(dev))) == (120,24,4)
    for i in main:
        assert all(f"e{i}-{p}-{s}" in known for p in ("U","G") for s in (442,443))
    for i in evals + dev:
        seeds = 16 if i in evals else 8
        assert all(f"e{i}-Q-U-{9000+k}" in known and f"e{i}-assessment-{10000+k}" in known for k in range(seeds))
    assert len(known)==1656 and len(jobs)==1704
    return dict(original=len(jobs),primary=len(known),ordered_job_ids_sha256=primary_digest(jobs),
                original_physical=80,primary_physical=len(physical),repeat_sources=repeats,
                main_sources=len(main),evaluation_contexts=len(evals),development_contexts=len(dev),
                forward_or_missing_dependencies=0,scientific_outcome_files_read=0)


if __name__ == "__main__":
    print(json.dumps(audit(),indent=2))
