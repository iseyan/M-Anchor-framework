# AgentProto B1 · Recovering an operation’s outcome

[日本語版](README.ja.md) · [Public posts](timeline.md) · [Contributions](contributions.md) · [Drafts and tests](external-references.md) · [Open questions](open-questions.md)

**Independent M-Anchor research notes.** This selection covers 30 public posts from 8–13 December 2026 UTC. It includes [Arjun Garg’s summary](https://mailarchive.ietf.org/arch/msg/agentproto/RcSc664frBAEoJYmxnDJIt6tEFs/), [the reply from Ise (Shuichi Kumon)](https://mailarchive.ietf.org/arch/msg/agentproto/rU9Hv1JOMFDBZVYK18CdMdsoE14/) and [Kayode Elekula’s proposed B1-9 text](https://mailarchive.ietf.org/arch/msg/agentproto/Lg5yxmGGAm2dmXl_hlOeQQxQukY/) at 23:04 UTC on 13 December. These are participants’ contributions. The record implies no working group decision or endorsement of M-Anchor.

## The hotel example

A hotel books a room, but the confirmation never reaches the requester. Later, two callers ask about that booking, and a relay loses the mapping between the two inquiries and their replies. Only caller A has permission to retrieve the outcome.

Suppose A makes a fresh inquiry. Its reply reliably identifies both that inquiry and the original booking. A now knows the outcome. B receives no booking data. The two older replies still cannot be matched to their respective inquiries from the available evidence.

That is a **proposed example of successful recovery**. It illustrates why a single “resolved” flag would lose information. See [Kumon’s question](https://mailarchive.ietf.org/arch/msg/agentproto/7CaAzLnqcB4sbCzdr-ggy63bjFY/), [Akhtanin’s expected result](https://mailarchive.ietf.org/arch/msg/agentproto/PdY9Sgpwk11k-APm48jyO5yFYSs/) and [Kumon’s follow-up](https://mailarchive.ietf.org/arch/msg/agentproto/cCsTAgjxG3Ds8pVxmPqePBtCmjk/).

## What each observation establishes

| What the participant observes | What remains open without further evidence |
| --- | --- |
| A checkpoint was approved. | Did the operation run? Did the requester receive its result? |
| A retrieval request was denied. | The denial alone cannot tell the requester whether the operation ran. As [Kumon clarified](https://mailarchive.ietf.org/arch/msg/agentproto/rU9Hv1JOMFDBZVYK18CdMdsoE14/), it also leaves intact any execution status already established by other reliable evidence. |
| A fresh reply establishes the booking outcome. | Which earlier inquiry each earlier reply answered. |
| One reservation exists. | How many times the booking handler ran. |
| The request record is no longer available. | Whether the operation ran and whether resubmission is safe. [Elekula’s B1-9 proposal](https://mailarchive.ietf.org/arch/msg/agentproto/Lg5yxmGGAm2dmXl_hlOeQQxQukY/) addresses both inferences. |

## Evidence behind the examples

| Case | Status in this record |
| --- | --- |
| [Inquiry and execution](experiments/inquiry-vs-execution/README.md) | Kumon reported a simulation comparing two services. |
| [Outcome recovery](experiments/outcome-recovery/README.md) | Proposed two-caller hotel scenario. Separate implementation tests cover parts of it. |
| [Reply correlation](experiments/correlation-loss/README.md) | Radiolaria reported an offline swap check on bank and kitchen records. The relay scenario is a proposal. |
| [Identifier expiry](experiments/retention-expiry/README.md) | Inference example. The cited venue test concerns an expired hold while its identifier is retained. |

## Why this belongs in M-Anchor

The project’s research question is how to record what becomes known while preserving distinctions that the evidence still leaves open. In this example the unit of assessment matters. A booking outcome, the history of a reply and authorization for a future action can each have a different answer. This interpretation is the project’s own.

The notes paraphrase public records. AI tools assisted in preparing the summaries and translations. The linked sources govern attribution and technical scope.
