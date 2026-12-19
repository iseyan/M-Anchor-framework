# AgentProto Q1 · Can a verifier establish that a lookup ran?

[Research records](README.md) · 17 December 2026 · [Regression at caf1661](https://github.com/agorail-labs/agentproto-freshness-demo/blob/caf166108074413fb90a6724f53d059d2f2ea88e/tests/test_lookup_verification.py)

A retained report says that a revocation lookup ran and returned a revoked status. How much of that history can a verifier corroborate?

[Lars distinguished a lookup attempt from its result](https://mailarchive.ietf.org/arch/msg/agentproto/fzniOBG6xEjsAFSjMWgpXbQTJ9w/). [Ise (Shuichi Kumon) proposed holding the report fixed](https://mailarchive.ietf.org/arch/msg/agentproto/qvrKvd2igcCKGOiSWTSaxk4RXWE/) while changing the underlying history. Arjun Garg implemented the pair and added the positive control.

| History known to the test author | Evidence available to the verifier | Garg's regression |
| --- | --- | --- |
| Lookup skipped | Report alone | `lookup_not_verified` |
| Lookup ran, record unavailable | Byte-identical report alone | `lookup_not_verified` |
| Lookup ran and the witness corroborates the result | Report and matching independent record | `lookup_verified_revoked` |

The first two cases explain why a verifier cannot infer that the lookup was skipped. The control shows which additional evidence changes the finding. The test concerns the lookup claim. The underlying revocation has its own evidentiary requirements.

## Comparison with VLC-1

Matthew Moore contributed [synthetic VLC-1 reconciliation vectors](https://github.com/MattyIceMatrix/vlc-1/tree/b5f3d8cbbd35963ae5184d848f95a3ce7ceec984/examples/octa-reconcile-vectors) based on a gateway journal and an independent witness log. A journal entry alone leaves the lookup unverified. A matching witness entry supports verification.

[Garg reported a cross-check against VLC-1 at 5766a2e](https://mailarchive.ietf.org/arch/msg/agentproto/ddHnNvntz177OlBB1h3nhLxdPp0/). His regression starts with a retained report. Moore's reconciliation starts with a journal entry. The reported agreement covers shared cases under the stated mapping between those inputs. It leaves equivalence of the two systems unestablished.

[Moore requested publication of the adapter, controlled cases and comparison matrix](https://mailarchive.ietf.org/arch/msg/agentproto/zQ95BWbT9r_zC0KHV7h10CpsmG8/). He highlighted the distinction between missing evidence and failed integrity checks. Publication of the comparison is unconfirmed in this edition. A follow-up review should check whether missing, conflicting and altered records retain distinct reasons.
