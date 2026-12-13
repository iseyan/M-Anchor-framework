# Which inquiry does a reply answer?

[Overview](../../README.md) · [日本語](../../README.ja.md) · [Source notes](../../external-references.md)

## Recorded offline check

[Andrii Akhtanin (Radiolaria)](https://mailarchive.ietf.org/arch/msg/agentproto/p7Et-CgCZ_KJhlYFuSt1WR9PKZE/) reported two pairs of replies. For each service, a reconciliation call and a duplicate submission returned the original receipt. The check held the recorded request IDs fixed and swapped the complete signed replies on copies of the records.

| Service | Signatures still valid | Signed request references matching before | Matching after swap | Verifier on modified copy |
| --- | --- | --- | --- | --- |
| Training bank | 2 of 2 | 2 of 2 | 0 of 2 | Refused |
| Kitchen | 2 of 2 | 2 of 2 | 0 of 2 | Refused |

The [script](https://github.com/AAkhtanin/radiolaria-experiments/blob/e31f1923977d269352350e1783693f88dae07f4b/experiments/order-recovery-kars/swap-attempts.mjs) compares the reference inside each signed reply with the expected request ID. The [published output](https://github.com/AAkhtanin/radiolaria-experiments/blob/e31f1923977d269352350e1783693f88dae07f4b/experiments/order-recovery-kars/swap-results.json) records the two refusals. Signature validity and a matching order still leave the question of which call the reply answers. The reference comparison detects the swap in this check.

## Proposed relay check

In the hotel variant a relay renumbers two inquiries under one Task. One succeeds and the other is denied. Replies arrive in reverse order after reconnection. The observations below are predictions for the proposed test.

| Relay evidence | Expected treatment |
| --- | --- |
| A reliable mapping from the original to the renumbered inquiry IDs is restored. | Use that mapping and the reply references to match each answer to its inquiry. |
| The mapping is lost and nothing else links calls to replies. | Leave the associations unresolved. The shared Task ID and arrival order cannot distinguish the two cases. |

If the callers have different disclosure permissions, guessing the mapping could expose the booking result to someone who may not receive it. The [two-caller extension](../outcome-recovery/README.md) asks whether a fresh authorized inquiry can recover the result while preserving that uncertainty.
