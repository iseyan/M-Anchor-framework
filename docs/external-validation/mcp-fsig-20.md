# MCP Financial Services Interest Group #20 · What happens to a held payment instruction?

[Research records](README.md) · 18 December 2026 JST · AI-assisted documentation

A payment under key K loses its response. A second instruction with identical arguments arrives while K is unresolved. After a handoff, the client learns that K occurred. That answer settles the first question. Did the user want a second payment?

## From outcome lookup to an intent test

[kingyewchoo opened issue #20](https://github.com/modelcontextprotocol/financial-services-interest-group/issues/20) with a proposal for an opt-in lookup after a lost response. [Ojus M Save (ojusave)](https://github.com/modelcontextprotocol/financial-services-interest-group/issues/20#issuecomment-7678147572) raised key durability across crashes and the scope of the caller's authorization. These discussions preceded the held-instruction test.

[Ise (Shuichi Kumon, iseyan) proposed a client-side test](https://github.com/modelcontextprotocol/financial-services-interest-group/issues/20#issuecomment-7795725018) with AI assistance, citing [atharnouman's model-retry example](https://github.com/atharnouman/living-agents-protocol/tree/15896e67e3c931333dac2caeb7dd94200214c882/examples/model-retry). Keep K at `occurred` and vary the evidence about the held instruction. Identical arguments cannot establish retry intent. A missing link to K cannot establish independence.

| Evidence about the second instruction | Expected client state | New payments |
| --- | --- | --- |
| Confirmed retry | Record a duplicate of K | 0 |
| Confirmed separate purchase, separately authorized and within budget after counting K | Send once under a fresh key | 1 |
| Neither relationship established | Keep one instruction visible and held for a decision | 0 |

A client that silently discards the third instruction would pass a payment-count check. Ise proposed checking its final state as well. All three cases retain the same outcome for K.

## Handoff and budget checks

[VoiceScapee](https://github.com/modelcontextprotocol/financial-services-interest-group/issues/20#issuecomment-7813803303) proposed recording who established intent and linking a separate payment back to K. [Mikhail Savchenko (Mikefluff)](https://github.com/modelcontextprotocol/financial-services-interest-group/issues/20#issuecomment-7815234689) added a second restart after saving K's outcome and before handling the instruction. [VoiceScapee](https://github.com/modelcontextprotocol/financial-services-interest-group/issues/20#issuecomment-7815839797) extended the check to repeated replies and preservation of the evidence source across restarts.

[Savchenko reported five local cases](https://github.com/modelcontextprotocol/financial-services-interest-group/issues/20#issuecomment-7817492524) using INITE Billing with simulated settlement. Three successive processes received the same reply. With no decision or only a model suggestion to retry, one instruction remained visible and held. Application confirmation marked it as a duplicate. For a separately approved 0.02 USDC purchase, counting the first 0.02 against a 0.03 cap kept it held. A 0.05 cap allowed one new payment.

[Savchenko also tested concurrent claims and interrupted sends](https://github.com/modelcontextprotocol/financial-services-interest-group/issues/20#issuecomment-7823798381) with two authorized workers. He proposed a negative control in which B shares the wallet but lacks authority to continue A's instruction.

## Independent implementation and controls

[Save reported an independent SQLite experiment](https://github.com/modelcontextprotocol/financial-services-interest-group/issues/20#issuecomment-7824026584). The [implementation notes at aca2f84](https://github.com/ojusave/mcp-call-outcome/blob/aca2f84b11abb37f3c8330e5408ab523974c68ea/README.md) describe the controls. The [published local log](https://github.com/ojusave/mcp-call-outcome/blob/aca2f84b11abb37f3c8330e5408ab523974c68ea/evidence/local.log) records 22 passing tests. Save reports four MCP SDK cases and 300 races within that suite. These results are attributed to Save. This record adds no independent rerun by Ise.

- **Continuation authority.** B could spend from the wallet but could neither claim A's instruction nor read its saved result, both while pending and after settlement. An explicit continuation grant allowed reconciliation under the existing key without signing or paying again.
- **Concurrent claims.** Before signing, the protected client committed the instruction claim, approval reference, key and budget reservation together. Across 100 races each with two and eight workers, each approval produced one transfer. Removing the existing-claim check produced two keys and two transfers in all 100 forced races despite saving both keys before sending. The negative control passes when it detects this failure.
- **Recovery.** Replacement workers retained the key and budget reservation while the outcome was unknown. Without an authoritative result, the reservation can remain pending indefinitely.

Save used host-local access checks, trusted test identities, simulated signatures and settlement, and assumed that the seller commits its effect and result together. The experiment did not run against INITE or establish OAuth interoperability or external payment guarantees.

## Status on 18 December

VoiceScapee [announced plans for the five cases](https://github.com/modelcontextprotocol/financial-services-interest-group/issues/20#issuecomment-7821247709) and [accepted the authority control for a January test](https://github.com/modelcontextprotocol/financial-services-interest-group/issues/20#issuecomment-7826258218). A gateway comparison was offered if the fixture is adapted to the agreed location. The cited discussion establishes neither completion of that comparison nor adoption by the interest group or MCP.
