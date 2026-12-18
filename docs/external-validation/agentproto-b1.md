# AgentProto B1 · Is the second booking a retry?

[Research records](README.md) · 17 December 2026 · Updated 18 December 2026 JST · [Evaluation at 0acaaa2](https://github.com/agorail-labs/agentproto-freshness-demo/blob/0acaaa27dc1abcd49b230b41a356d53d4f767535/b1-relationship/README.md)

A hotel confirms booking O. After a handoff, the successor receives an authorized request C with the same details. The guest might want a second room or might be retrying the first booking. Completing O and authorizing C leave both histories possible.

## Contributions

- [Nika Novak raised participant replacement](https://github.com/ietf-wg-agentproto/agentic-ai-usecases-requirements/issues/101#issuecomment-7671566146). [Ise (Shuichi Kumon) distinguished two questions](https://mailarchive.ietf.org/arch/msg/agentproto/FK9ny-1tEWjNc__UjvrQSa01Chg/). Can the recipient associate an outcome with O? Can it establish how C relates to O? Ise illustrated the distinction with the hotel example at the [interim meeting](https://datatracker.ietf.org/doc/chatlog-interim-2026-agentproto-01-202612160900/).
- Kayode Elekula proposed [DMS correlation metadata](https://mailarchive.ietf.org/arch/msg/agentproto/r3HoDzoJxbcjHh96AdSwEHaz9mw/) and [directional relationship assertions](https://mailarchive.ietf.org/arch/msg/agentproto/avVhwVi_u5tgk3HXGVxUdjQ0uGM/). Tirumal Reddy (Tiru) clarified that the application decides whether to retry, as recorded in the [upstream attribution](https://github.com/agorail-labs/agentproto-freshness-demo/blob/0acaaa27dc1abcd49b230b41a356d53d4f767535/b1-relationship/README.md#attribution).
- Arjun Garg designed and implemented the experiment, including the evidence-removal comparison. In ER1 and ER2, removing the relationship assertions leaves byte-identical inputs for the verifier. Both yield `Unknown`. See the [upstream attribution](https://github.com/agorail-labs/agentproto-freshness-demo/blob/0acaaa27dc1abcd49b230b41a356d53d4f767535/b1-relationship/README.md#attribution) for the wider discussion.

## Review of the fixtures

[Ise's review](https://mailarchive.ietf.org/arch/msg/agentproto/cMl_V0Er1wDEPq5tN8dxYgia1DA/) and [Garg's revision](https://mailarchive.ietf.org/arch/msg/agentproto/CC1oxyoL6YF_vahjBZ9KrUWoZ_0/) concern which evidence produced a finding. The [scenario table](https://github.com/agorail-labs/agentproto-freshness-demo/blob/0acaaa27dc1abcd49b230b41a356d53d4f767535/b1-relationship/SCENARIOS.md) records the revised cases.

| Cases | Review finding | Garg's revision |
| --- | --- | --- |
| NC08 / NC12 | The expected retry finding could pass with only one valid assertion after an ID change. | NC08 re-signs both assertions and checks both sources. NC12 retains the invalid duplicate case. |
| NC13 / NC14 | Ise supplied a counterexample in which two issuers use the same ID and only A retracts. | An authenticated retraction targets the source and ID together. B's independent assertion survives both input orders. |

[Ise's follow-up](https://mailarchive.ietf.org/arch/msg/agentproto/s2b9QB4XgOzR4oQMPE6YBQ0LUXU/) reported AI-assisted reproduction of 36 expected findings and 53 passing B1 tests. These figures describe the reviewed revision. They do not establish a separate manual run by Ise.

## Open checks at this revision

In the public B1 outcome-check thread, [Elekula agreed that both cases raised in the follow-up should be tested](https://mailarchive.ietf.org/arch/msg/agentproto/ZqCnb9-wZI1rqhCsmQcFknfok0Q/). The expectations below follow that reply. The conflict outcome applies his earlier rule that conflicting assertions yield `Unknown`. The reverse-order check follows Garg's order-invariance cases. Implementation in a later revision remains open here.

1. **Retraction time.** In [NC13](https://github.com/agorail-labs/agentproto-freshness-demo/blob/0acaaa27dc1abcd49b230b41a356d53d4f767535/b1-relationship/fixtures/B1-NC13.json), A asserts `retry-of` and B asserts `independent-of` under the same ID. Move A's retraction into the future. Before its issue time, the retraction is pending and A's assertion remains effective, so the conflict should yield `Unknown`. At issuance and afterwards, a valid retraction removes only the assertion identified by A's source and the ID. Repeat in reverse order. If the sole valid assertion is withdrawn, the relationship remains `Unknown` rather than taking the opposite value.
2. **Reference access.** In [R12](https://github.com/agorail-labs/agentproto-freshness-demo/blob/0acaaa27dc1abcd49b230b41a356d53d4f767535/b1-relationship/fixtures/B1-R12.json), the holder alone retains the reference. If one permission governs both the reference and the relationship assertions, denying it should leave the successor unable to identify O, although the holder keeps the reference. With separate permissions, test each independently. Access to the reference does not authorize retrieval of the outcome, and recovering either leaves the relationship to C unestablished.

For each test, inspect the surviving evidence as well as the final label. A correct label alone missed the original NC08 problem.

## 18 December 2026 · Proposed wording for recovery

In a [public reply to the B1 thread](https://mailarchive.ietf.org/arch/msg/agentproto/08eRFt3aNenJAfWaQAHUgrrE09I/), Arjun Garg credited Kayode Elekula's proposal and Ise's handoff example as the basis for his evaluation. Garg proposed adding text to [§6.1.5 (Recovery)](https://datatracker.ietf.org/doc/html/draft-manyfolks-agentproto-arch-01#section-6.1.5) of the candidate architecture to complement [§6.1.2](https://datatracker.ietf.org/doc/html/draft-manyfolks-agentproto-arch-01#section-6.1.2).

Applied to the hotel example, Garg's proposed wording leaves the relationship between C and O unknown if authorized application assertions cannot establish it. The successor can resume the dialog, learn that O succeeded and verify that C is authorized while still lacking grounds to distinguish a retry from a second booking. Retrieving O's outcome requires separate authorization. The application decides whether to retry.

Garg said he would continue the detailed evaluation in the repository. This entry records his proposal to the mailing list. Incorporation into the draft and working group agreement remain unconfirmed.
