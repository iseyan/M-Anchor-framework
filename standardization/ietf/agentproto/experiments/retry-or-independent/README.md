# Why confirming one booking can still leave a decision open

**M-Anchor handoff simulation, 14 December 2026**  
Shuichi Kumon (Ise), independent researcher, Japan

## What the numbers mean

An agent submitted an authorized operation. The reply was lost. A successor can see the original request ID and has permission to act on a follow-up. The follow-up could repeat the same instruction or ask for something additional. The simulator knows which. The agent sometimes cannot tell.

The same 24 agent replacement cases are replayed under four policies. The simulation uses programmed rules. No language model, live transaction or third-party service took part. The question is what a successor can safely do with limited evidence.

| Policy | Duplicate effects among 8 retries at risk | Independent requests missed out of 12 | Required retries missed out of 4 |
| --- | ---: | ---: | ---: |
| Reset state on a new dialog and grant (reset) | 8 | 0 | 0 |
| Wait for definitive nonexecution (hold) | 0 | 10 | 2 |
| Check the relationship and act if unknown (allow_unknown) | 4 | 0 | 1 |
| Check the relationship and wait if unknown (strict) | 0 | 5 | 2 |

The last two rows differ only in how they handle an unknown relationship. Waiting prevents four duplicates. It also leaves five more independent requests and one more necessary retry unfinished by the deadline.

[Read the saved totals](results/summary.csv) or [inspect each decision and event](results/cases.csv). Select context **replace**. In the summary select proof **all**. The verified and missing rows partition that total.

## Reconstruct the denominators

The 24 cases cross three possible histories of the original action (already happened, happens later, never happens), two kinds of request (retry or independent), two states of the reference (verified or missing), and two states of the final receipt (arrives or remains absent). The candidate can execute at most once. The server never merges two submissions automatically. The observation window closes at tick 7.

- **8 opportunities for duplication.** The original action takes effect in two histories. Combine each with a retry, either reference state and either receipt state. In four cases the reference is missing. Acting immediately in those four creates four duplicates. Waiting prevents them.
- **12 independent requests.** Six have no reference. The strict rule releases one of those six because the receipt conclusively rules out any effect from the original operation. The other five miss the deadline. Acting on missing references misses none of the twelve.
- **4 needed retries.** The original action never takes effect. The two policies also differ here, as the last column shows. A lack of duplication alone says little about completion.

These are counts from an enumerated design. They cannot estimate how often a live system fails. The full simulation has 72 scenarios across three continuity conditions and four policies, giving 288 records. An evaluation that starts with a confirmed first action would address a different question. It would eliminate the four cases requiring a retry and focus on whether a follow-up is a second instruction.

## Reproduce locally

Use Python 3.10 or later. Only the standard library is needed. In the directory that contains this README, run the following commands.

```sh
python -B -m unittest -v
python -B experiment.py --out rerun
python -B verify_counts.py
```

The last command compares all three files with the saved results and recounts the three outcomes from event times in the individual records. It also checks the supplied file hashes. The package was tested with Python 3.12.16. All 14 unit tests passed, and the three regenerated files matched the saved files byte for byte. This is a rerun of the same implementation. The proposed independent review is a separate, future activity.

## Sources and scope

The experiment and its unit tests are unchanged from the original v1.0 archive. This note and the recount script explain how to verify the results. AI assisted with the simulation and these materials.

- [Original handoff question from Nika Novak](https://github.com/ietf-wg-agentproto/agentic-ai-usecases-requirements/issues/101#issuecomment-7671566146)
- [My example of two indistinguishable requests](https://mailarchive.ietf.org/arch/msg/agentproto/FK9ny-1tEWjNc__UjvrQSa01Chg/)
- [My question on missing evidence and independence](https://mailarchive.ietf.org/arch/msg/agentproto/T3H7S8S9TAqeEcUhqweh_VCbne4/)
- [Kayode Elekula’s later proposal on application assertions](https://mailarchive.ietf.org/arch/msg/agentproto/r3HoDzoJxbcjHh96AdSwEHaz9mw/)

The links document the discussion. The simulation results belong to this study. They carry no IETF endorsement.
