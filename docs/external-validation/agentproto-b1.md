# AgentProto B1 · Is the second booking a retry?

[Research records](README.md) · 17 December 2026 · [Evaluation at 0acaaa2](https://github.com/agorail-labs/agentproto-freshness-demo/blob/0acaaa27dc1abcd49b230b41a356d53d4f767535/b1-relationship/README.md)

A hotel confirms booking O. After a handoff, the successor receives an authorized request C with the same details. The guest might want a second room or might be retrying the first booking. Completing O and authorizing C leave both histories possible.

## Contributions

- [Nika Novak raised participant replacement](https://github.com/ietf-wg-agentproto/agentic-ai-usecases-requirements/issues/101#issuecomment-7671566146). [Ise (Shuichi Kumon) distinguished two questions](https://mailarchive.ietf.org/arch/msg/agentproto/FK9ny-1tEWjNc__UjvrQSa01Chg/). Can the recipient associate an outcome with O? Can it establish how C relates to O? Ise illustrated the distinction with the hotel example at the [interim meeting](https://datatracker.ietf.org/doc/chatlog-interim-2026-agentproto-01-202612160900/).
- Kayode Elekula proposed [DMS correlation metadata](https://mailarchive.ietf.org/arch/msg/agentproto/r3HoDzoJxbcjHh96AdSwEHaz9mw/) and [directional relationship assertions](https://mailarchive.ietf.org/arch/msg/agentproto/avVhwVi_u5tgk3HXGVxUdjQ0uGM/). Tirumal Reddy (Tiru) clarified that the application decides whether to retry.
- Arjun Garg designed and implemented the experiment, including the evidence-removal comparison. In ER1 and ER2, removing the relationship assertions leaves byte-identical inputs for the verifier. Both yield `Unknown`. See the [upstream attribution](https://github.com/agorail-labs/agentproto-freshness-demo/blob/0acaaa27dc1abcd49b230b41a356d53d4f767535/b1-relationship/README.md#attribution) for the wider discussion.

## Review of the fixtures

[Ise's review](https://mailarchive.ietf.org/arch/msg/agentproto/cMl_V0Er1wDEPq5tN8dxYgia1DA/) and [Garg's revision](https://mailarchive.ietf.org/arch/msg/agentproto/CC1oxyoL6YF_vahjBZ9KrUWoZ_0/) concern which evidence produced a finding. The [scenario table](https://github.com/agorail-labs/agentproto-freshness-demo/blob/0acaaa27dc1abcd49b230b41a356d53d4f767535/b1-relationship/SCENARIOS.md) records the revised cases.

| Cases | Review finding | Garg's revision |
| --- | --- | --- |
| NC08 / NC12 | The expected retry finding could pass with only one valid assertion after an ID change. | NC08 re-signs both assertions and checks both sources. NC12 retains the invalid duplicate case. |
| NC13 / NC14 | Ise supplied a counterexample in which two issuers use the same ID and only A retracts. | An authenticated retraction targets the source and ID together. B's independent assertion survives both input orders. |

[Ise's follow-up](https://mailarchive.ietf.org/arch/msg/agentproto/s2b9QB4XgOzR4oQMPE6YBQ0LUXU/) reported AI-assisted reproduction of 36 expected findings and 53 passing B1 tests. These figures describe the reviewed revision. They do not establish a separate manual run by Ise.

## Open checks at this revision

In the public B1 outcome-check thread, Elekula supported testing both cases raised in the follow-up. The following expectations describe his proposed semantics. Implementation in a later revision remains open here.

1. **Retraction time.** In [NC13](https://github.com/agorail-labs/agentproto-freshness-demo/blob/0acaaa27dc1abcd49b230b41a356d53d4f767535/b1-relationship/fixtures/B1-NC13.json), move the retraction into the future. Before issuance, conflicting assertions should yield `Unknown`. At issuance and afterwards, a valid retraction removes only A. Repeat in reverse order. If the sole valid assertion is withdrawn, the relationship remains unknown.
2. **Reference access.** In [R12](https://github.com/agorail-labs/agentproto-freshness-demo/blob/0acaaa27dc1abcd49b230b41a356d53d4f767535/b1-relationship/fixtures/B1-R12.json), the holder alone retains the reference. Denying shared access should leave the successor unable to identify O. With separate permissions, test each independently. A successor may identify O while lacking access to its outcome or evidence of its relationship to C.

For each test, inspect the surviving evidence as well as the final label. A correct label alone missed the original NC08 problem.
