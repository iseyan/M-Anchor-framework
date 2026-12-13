# Questions still open in this snapshot

[Overview](README.md) · [日本語](README.ja.md) · [Contributions](contributions.md)

This selection includes [Garg’s summary](https://mailarchive.ietf.org/arch/msg/agentproto/RcSc664frBAEoJYmxnDJIt6tEFs/) and subsequent posts through [Elekula’s B1-9 proposal](https://mailarchive.ietf.org/arch/msg/agentproto/Lg5yxmGGAm2dmXl_hlOeQQxQukY/) at 23:04 UTC on 13 December 2026. The suggested checks below are research notes from this project. They impose no protocol requirement.

## What identifies an operation after reconnection?

[Witaseck](https://mailarchive.ietf.org/arch/msg/agentproto/HzOChuUk_VFDRD7fgz7zDUnSn_Y/) and [Wright](https://mailarchive.ietf.org/arch/msg/agentproto/PhxbTQmDVIHQudQJO5CQApjNQyE/) favor an identifier known before the first send. [Reddy](https://mailarchive.ietf.org/arch/msg/agentproto/IuSzLapWgExiwXaoqnrY2GdeCJ8/) proposed resuming the dialog to inquire about the request. [Elekula](https://mailarchive.ietf.org/arch/msg/agentproto/cva-H0oX50t-o0r9pHylGF91bkU/) asked whether existing request and Task correlation is sufficient. His [subsequent proposal](https://mailarchive.ietf.org/arch/msg/agentproto/Lg5yxmGGAm2dmXl_hlOeQQxQukY/) assigns dialog resumption to B1-6 and individual request identification and outcome retrieval to a separate B1-9.

A discriminating example would put two requests into the same dialog, lose their original replies, then query just one. Which information available to the requester and the delegate picks out that operation? Does it survive renumbering at a relay? An answer should specify the evidence used.

## Can recovery succeed without reconstructing the past?

[Akhtanin’s proposed case](https://mailarchive.ietf.org/arch/msg/agentproto/PdY9Sgpwk11k-APm48jyO5yFYSs/) gives a conditional answer. A fresh authorized reply can establish the original outcome. The binding of that reply must cover both the current inquiry and the original operation. Old mappings can remain unknown.

The [two-caller test plan](experiments/outcome-recovery/README.md) includes a control where the fresh reply lacks a reliable operation binding. A separate [correlation check](experiments/correlation-loss/README.md) asks what changes if the relay recovers its mapping.

## What survives a change in authority or participant?

[Ise (Shuichi Kumon)](https://mailarchive.ietf.org/arch/msg/agentproto/gAe9Xlxp46naoQpGsvOpqxLS8wI/) asks what can be learned when a request for information is refused. [Novak’s handover example](https://github.com/ietf-wg-agentproto/agentic-ai-usecases-requirements/issues/101#issuecomment-7671566146) adds a different participant, a new dialog and new authority. Evidence of an earlier effect may arrive later. What information can legitimately be carried forward, and who may retrieve it?

## What belongs in the use case?

[Orie](https://mailarchive.ietf.org/arch/msg/agentproto/-2dFnS1vXT2XddwsStDlYFwpqIw/) asked about the boundary. [Kumon](https://mailarchive.ietf.org/arch/msg/agentproto/jdLraa3HX9mC7KqosCCNKsQKIkU/) focused on what a message communicates, and [Elekula](https://mailarchive.ietf.org/arch/msg/agentproto/o4T9nAZCks1EAzQUl9ILyrfzzfc/) distinguished preservation of dialog context from application recovery. The [hotel example](https://www.ietf.org/archive/id/draft-ietf-agentproto-usecases-requirements-01.html#section-4.2.3) offers a place to illustrate that distinction. The placement of a requirement, the choice of identifier, retry policy and any particular encoding remain separate decisions.

## Updating this record

For each later change, record the public message or versioned section, its date and the precise change. Distinguish a participant’s proposal, an editor’s stated intention, text actually present in a working group draft and an observed test result. A newer finding can be recorded alongside the earlier evidence so that the scope of each remains visible.
