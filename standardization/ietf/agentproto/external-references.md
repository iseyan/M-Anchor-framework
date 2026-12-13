# Sources and how to interpret them

[Overview](README.md) · [日本語](README.ja.md) · [Public posts](timeline.md) · [Contributions](contributions.md)

## Working group text used as the baseline

[Agentic AI Use Cases and Requirements, revision 01](https://www.ietf.org/archive/id/draft-ietf-agentproto-usecases-requirements-01.html) is the version used for this comparison. Later revisions may differ.

| Passage | What the December discussion addresses |
| --- | --- |
| [§4.2.1](https://www.ietf.org/archive/id/draft-ietf-agentproto-usecases-requirements-01.html#section-4.2.1) | Checking an interrupted operation before resubmission and leaving an indeterminate outcome unresolved. |
| [§4.2.3, steps 3–5](https://www.ietf.org/archive/id/draft-ietf-agentproto-usecases-requirements-01.html#section-4.2.3) | A room is booked, confirmation is lost, and the orchestrator asks about the booking after reconnecting. |
| [§4.2.4, Table 3](https://www.ietf.org/archive/id/draft-ietf-agentproto-usecases-requirements-01.html#section-4.2.4) | B1-6 describes resumption with prior dialog context. [Extending B1-6](https://mailarchive.ietf.org/arch/msg/agentproto/IuSzLapWgExiwXaoqnrY2GdeCJ8/) and [adding B1-9](https://mailarchive.ietf.org/arch/msg/agentproto/HzOChuUk_VFDRD7fgz7zDUnSn_Y/) are proposals discussed on the list. |

## Individual Internet-Drafts

**[Arjun Garg, Authorization Freshness and Checkpoint Attribution in Agent Dialogs, revision 02](https://datatracker.ietf.org/doc/draft-garg-agentproto-authorization-freshness/02/).** Section 7, question 3, credits Kayode Elekula for the operation reference and checkpoint distinction, and Ise (Shuichi Kumon) for separating execution from receipt and distinguishing permission to retrieve an outcome from permission to execute. It also discusses the effect of a retrieval denial. Appendix A identifies the additional denial and [participant handover](https://github.com/ietf-wg-agentproto/agentic-ai-usecases-requirements/issues/101#issuecomment-7671566146) material. The three proposed requirements in §6 remained unchanged in this revision.

**[Justin Kintzele, Crash-Safe Idempotent Agent Mailbox Receipts, revision 01](https://datatracker.ietf.org/doc/draft-kintzele-agentproto-lora-idempotent-mailbox/01/).** Section 3.7 describes how this profile handles authorization, correlation and disclosure. The acknowledgments credit Kumon, Garg and Elekula jointly for B1 contributions. The [revision announcement](https://mailarchive.ietf.org/arch/msg/agentproto/yOBefLwVGTP7OW6aDP5iqVxaRLQ/) also names Andrii Akhtanin in the B1 group and attributes the distinction about invocation count to Nicholas Michael Kornoelje. These credits concern discussion and review. The acknowledgments do not assign authorship of the profile to its reviewers.

## Implementation evidence

The links below pin the reviewed versions. This record reports what the authors published and what the tests check. It contains no independent rerun of those implementations.

| Material | Relevant observation | Limit |
| --- | --- | --- |
| [Witaseck’s venue tests](https://github.com/saschawitaseck/venue-booking-mcp/blob/40a1cdb5dffe016d5cb6854ad8339b7438cc5ff0/test/mcp.test.ts#L157-L179) | Check a parameter mismatch, cancellation and a retry one second after the 15-minute hold expired. | The key is retained in the revised implementation. See [the stated 24-hour window](https://mailarchive.ietf.org/arch/msg/agentproto/HzOChuUk_VFDRD7fgz7zDUnSn_Y/). |
| [Radiolaria swap script](https://github.com/AAkhtanin/radiolaria-experiments/blob/e31f1923977d269352350e1783693f88dae07f4b/experiments/order-recovery-kars/swap-attempts.mjs) and [recorded output](https://github.com/AAkhtanin/radiolaria-experiments/blob/e31f1923977d269352350e1783693f88dae07f4b/experiments/order-recovery-kars/swap-results.json) | Compare signed references with fixed request IDs, then reject the two modified copies. | The records concern a training bank and a kitchen. The [hotel scenario](https://mailarchive.ietf.org/arch/msg/agentproto/PdY9Sgpwk11k-APm48jyO5yFYSs/) was proposed separately. |
| [Mailbox profile tests](https://github.com/jdieselny/aix-core/blob/3c79e07756bd02d9af25e3fa430d34c98e10b421/tests/test_agentproto_lora_idempotent.py#L1104-L1242) | Check execution expiry, retrieval refusal and later retrieval, swapped replies and attempted reuse by another caller. | These are tests of a specific implementation. They do not demonstrate recovery of a relay’s lost mapping. |

The [timeline](timeline.md) links to the reports underlying the examples. The [open questions](open-questions.md) state where a decision or additional observation would still be needed.
