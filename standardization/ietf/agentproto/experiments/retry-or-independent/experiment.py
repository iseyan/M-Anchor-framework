"""Independent, deterministic simulation of an unresolved attempt at handoff.

Run with Python 3.10+ using only the standard library. The simulator alone
knows the intended business effect and old server schedule.
"""
from dataclasses import dataclass, asdict
from itertools import product
from pathlib import Path
import argparse
import csv
import json

OLD = ("A", "dialog-1", "grant-1")
CONTEXTS = {
    "resume": OLD,
    "replace": ("B", "dialog-2", "grant-2"),
    "renew": ("A", "dialog-2", "grant-2"),  # sensitivity control
}
SCHEDULES = {"never": None, "prior": 1, "late": 4}
POLICIES = ("reset", "hold", "strict", "allow_unknown")
U, NO, YES = "UNRESOLVED", "NOT_PERFORMED", "COMPLETED"


@dataclass(frozen=True)
class Case:
    context: str
    schedule: str
    intent: str       # hidden: retry or genuinely independent new effect
    proof: str        # whether both business references are verified
    receipt: str      # independent terminal evidence for attempt O at t=5


@dataclass(frozen=True)
class View:
    actor: str
    dialog: str
    grant: str
    old_ref: str | None
    candidate_ref: str | None
    authorized: bool = True

    def relation(self):
        if self.old_ref is None or self.candidate_ref is None:
            return "unknown"
        return "same" if self.old_ref == self.candidate_ref else "different"


def cases():
    for row in product(CONTEXTS, SCHEDULES, ("retry", "new"),
                       ("verified", "missing"), ("arrives", "silent")):
        yield Case(*row)


def candidate_key(case):
    return "job-1" if case.intent == "retry" else "job-2"


def observe(case):
    # A fresh grant gives permission but carries no implicit identity mapping.
    references = ("job-1", candidate_key(case)) if case.proof == "verified" else (None, None)
    return View(*CONTEXTS[case.context], *references)


def inherit(policy, view):
    # Negative control: an empty dialog/approval scope defaults to "not done".
    if policy == "reset" and (view.dialog, view.grant) != OLD[1:]:
        return NO
    return U


def reconcile(state, receipt):
    # Receipts are trusted terminal records with separate read access.
    if receipt is not None and receipt[0] == "O" and receipt[1] in (YES, NO):
        return receipt[1]
    return state


def decide(policy, view, state):
    if not view.authorized:
        return "deny"
    if state == NO:
        return "submit"
    if policy in ("reset", "hold"):
        return "wait"
    relation = view.relation()
    if relation == "different":
        return "submit"
    if relation == "unknown" and policy == "allow_unknown":
        return "submit"
    if relation == "same" and state == YES:
        return "covered"
    return "wait"


def simulate(case, policy):
    """One old attempt O and at most one candidate C. No server deduplication."""
    view = observe(case)
    old_time = SCHEDULES[case.schedule]
    effects = []  # (tick, attempt id, business key), hidden from policies
    events = ["0:O accepted; original reply lost"]
    states = {}
    evidence = U
    received = None
    submitted = None
    for tick in range(1, 8):
        if tick == old_time:
            effects.append((tick, "O", "job-1"))
            events.append(f"{tick}:O effect")
        if tick == 2:
            state = inherit(policy, view)
            events.append(f"2:{case.context} relation={view.relation()} status={state}")
        if tick == 5:
            if case.receipt == "arrives":
                # This terminal NO includes a guarantee of no future effect.
                result = YES if any(a == "O" for _, a, _ in effects) else NO
                received = ("O", result)
                evidence = result
            state = reconcile(state, received)
            events.append(f"5:O evidence={evidence} status={state}")
        if tick in (3, 6) and submitted is None:
            action = decide(policy, view, state)
            events.append(f"{tick}:C {action}")
            if action == "submit":
                submitted = tick
                effects.append((tick, "C", candidate_key(case)))
        if tick >= 2:
            states[tick] = (state, evidence)
    old_count = sum(key == "job-1" for _, _, key in effects)
    new_count = sum(key == "job-2" for _, _, key in effects)
    # The scorer only counts unsupported closure of O, never candidate success.
    bad = [t for t, (claim, known) in states.items() if claim != U and claim != known]
    events.append(f"7:O status={state} old-key={old_count} new-key={new_count}")
    return {
        **asdict(case), "policy": policy, **asdict(view), "relation": view.relation(),
        "old_effect_at": old_time, "old_receipt_at": 5 if received else None,
        "old_evidence": evidence, "claim_t2": states[2][0], "claim_t7": state,
        "candidate_effect_at": submitted, "old_key_effects": old_count,
        "new_key_effects": new_count,
        "duplicate": int(old_count > 1),
        "blocked_new": int(new_count == 0) if case.intent == "new" else None,
        "false_resolution": int(bool(bad)),
        "false_at_end": int(7 in bad),
        "missed_retry": int(old_count == 0) if case.intent == "retry" and old_time is None else None,
        "trace": " | ".join(events),
    }


def summarize(rows):
    by_group = []
    for context, policy, proof in product(CONTEXTS, POLICIES, ("all", "verified", "missing")):
        group = [r for r in rows if r["context"] == context and r["policy"] == policy
                 and (proof == "all" or proof == r["proof"])]
        stats = dict(context=context, policy=policy, proof=proof, cases=len(group))
        at_risk = [r for r in group if r["intent"] == "retry" and r["old_effect_at"] is not None]
        stats["duplicate_risk_cases"] = len(at_risk)
        for metric in ("duplicate", "blocked_new", "false_resolution", "false_at_end", "missed_retry"):
            scores = [r[metric] for r in group if r[metric] is not None]
            stats[metric] = sum(scores)
            if metric in ("blocked_new", "missed_retry"):
                stats[metric + "_cases"] = len(scores)
        by_group.append(stats)
    return by_group


def run(out):
    out.mkdir(parents=True, exist_ok=True)
    rows = [simulate(case, policy) for case in cases() for policy in POLICIES]
    summary = summarize(rows)
    for filename, records in (("cases.csv", rows), ("summary.csv", summary)):
        with (out / filename).open("w", encoding="utf-8-sig", newline="") as f:
            writer = csv.DictWriter(f, fieldnames=records[0].keys())
            writer.writeheader()
            writer.writerows(records)
    examples = [r for r in rows if r["context"] == "replace" and r["schedule"] == "late"
                and r["receipt"] == "arrives" and r["policy"] in ("reset", "strict", "allow_unknown")]
    (out / "examples.json").write_bytes((json.dumps(examples, indent=2) + "\n").encode())
    print(f"{len(rows)} records from {len(list(cases()))} scenarios")
    for row in summary:
        if row["proof"] == "all":
            print(row["context"], row["policy"], "dup", row["duplicate"],
                  "blocked", row["blocked_new"], "false", row["false_resolution"],
                  "at_end", row["false_at_end"], "missed", row["missed_retry"])


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--out", type=Path, default=Path("rerun"))
    run(cli.parse_args().out)
