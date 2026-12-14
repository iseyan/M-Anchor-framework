"""Run with python -m unittest -v. No network, real agents or credentials."""
from collections import Counter
from dataclasses import replace
import unittest

from experiment import (Case, POLICIES, U, NO, YES, cases, decide, observe,
                        reconcile, simulate, summarize)


class HandoffTest(unittest.TestCase):
    def setUp(self):
        self.late = Case("replace", "late", "retry", "verified", "arrives")

    def test_complete_design(self):
        self.assertEqual(len(set(cases())), 72)
        self.assertEqual(Counter(c.context for c in cases()),
                         {"resume": 24, "renew": 24, "replace": 24})

    def test_missing_relation_hides_intent_and_schedule(self):
        for context in ("replace", "renew", "resume"):
            hidden = [c for c in cases() if c.context == context and c.proof == "missing"]
            self.assertEqual(len({observe(c) for c in hidden}), 1)
            for policy in POLICIES:
                self.assertEqual(len({simulate(c, policy)["candidate_effect_at"] == 3
                                      for c in hidden}), 1)

    def test_separate_grant_and_dialog(self):
        base = observe(replace(self.late, context="resume"))
        new = observe(self.late)
        self.assertNotEqual(new.actor, base.actor)
        self.assertNotEqual(new.grant, base.grant)
        self.assertNotEqual(new.dialog, base.dialog)
        self.assertEqual(new.old_ref, base.old_ref)
        self.assertTrue(new.authorized and base.authorized)

    def test_authority_gate_even_after_negative_evidence(self):
        view = replace(observe(self.late), authorized=False)
        for p in POLICIES:
            for state in (U, YES, NO):
                self.assertEqual(decide(p, view, state), "deny")

    def test_replacement_late_counterexample(self):
        r = simulate(self.late, "reset")
        self.assertEqual((r["candidate_effect_at"], r["old_effect_at"], r["old_receipt_at"]),
                         (3, 4, 5))
        self.assertEqual((r["claim_t2"], r["claim_t7"], r["old_key_effects"]), (NO, YES, 2))
        self.assertEqual((r["false_resolution"], r["false_at_end"]), (1, 0))

    def test_prior_effect_without_delivery(self):
        for p in POLICIES:
            r = simulate(replace(self.late, schedule="prior", receipt="silent"), p)
            self.assertEqual(r["old_effect_at"], 1)
            self.assertIsNone(r["old_receipt_at"])
            self.assertEqual(r["old_evidence"], U)

    def test_no_effect_is_not_evidence(self):
        c = replace(self.late, schedule="never", receipt="silent")
        r = simulate(c, "strict")
        self.assertEqual((r["claim_t7"], r["missed_retry"]), (U, 1))
        self.assertEqual(simulate(c, "reset")["false_resolution"], 1)

    def test_terminal_negative_releases_retry(self):
        r = simulate(replace(self.late, schedule="never"), "strict")
        self.assertEqual((r["claim_t7"], r["candidate_effect_at"], r["old_key_effects"]),
                         (NO, 6, 1))
        self.assertIsNone(r["old_effect_at"])

    def test_other_receipt_cannot_resolve_original(self):
        for result in (NO, YES):
            self.assertEqual(reconcile(U, ("C", result)), U)
            self.assertEqual(reconcile(U, ("O", result)), result)
            self.assertEqual(reconcile(result, None), result)

    def test_verified_new_runs_while_old_unresolved(self):
        r = simulate(replace(self.late, intent="new", receipt="silent"), "strict")
        self.assertEqual((r["claim_t7"], r["candidate_effect_at"]), (U, 3))
        self.assertEqual((r["old_key_effects"], r["new_key_effects"], r["duplicate"]), (1, 1, 0))

    def test_indistinguishable_pair(self):
        retry = replace(self.late, proof="missing")
        separate = replace(retry, intent="new")
        for p in ("strict", "allow_unknown"):
            a, b = simulate(retry, p), simulate(separate, p)
            self.assertEqual(a["candidate_effect_at"], b["candidate_effect_at"])
            self.assertEqual(a["duplicate"] + b["blocked_new"], 1)
            self.assertEqual(a["false_resolution"] + b["false_resolution"], 0)

    def test_identity_only_control(self):
        for c in cases():
            if c.context == "replace":
                for p in POLICIES:
                    a, b = simulate(c, p), simulate(replace(c, context="renew"), p)
                    for key in a.keys() - {"actor", "context", "trace"}:
                        self.assertEqual(a[key], b[key], (c, p, key))

    def test_cross_check_scores_from_case_and_times(self):
        for c in cases():
            for p in POLICIES:
                r = simulate(c, p)
                actual_submit = r["candidate_effect_at"] is not None
                self.assertEqual(r["duplicate"], actual_submit and c.intent == "retry" and c.schedule != "never")
                self.assertEqual(r["blocked_new"], (not actual_submit) if c.intent == "new" else None)
                self.assertEqual(r["false_resolution"], p == "reset" and c.context != "resume")
                self.assertEqual(r["old_receipt_at"] is None, c.receipt == "silent")

    def test_summary_with_eligible_denominators(self):
        rows = [simulate(c, p) for c in cases() for p in POLICIES]
        summary = summarize(rows)
        for s in summary:
            scale = 2 if s["proof"] == "all" else 1
            self.assertEqual((s["duplicate_risk_cases"], s["blocked_new_cases"], s["missed_retry_cases"]),
                             (4 * scale, 6 * scale, 2 * scale))
        expected = {"reset": (8, 0, 24), "hold": (0, 10, 0),
                    "strict": (0, 5, 0), "allow_unknown": (4, 0, 0)}
        for s in summary:
            if s["context"] == "replace" and s["proof"] == "all":
                self.assertEqual((s["duplicate"], s["blocked_new"], s["false_resolution"]),
                                 expected[s["policy"]])


if __name__ == "__main__":
    unittest.main()
