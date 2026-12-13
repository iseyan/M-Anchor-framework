# Does a status inquiry instruct a service to proceed?

[Overview](../../README.md) · [日本語](../../README.ja.md) · [Source notes](../../external-references.md)

**Evidence.** [Ise (Shuichi Kumon) reported a simulation](https://mailarchive.ietf.org/arch/msg/agentproto/yFRE-rN2WDX2X8nuK29Od-h0eJQ/) on 11 December 2026. The table describes that report. It does not supply a new run or reconstruct the original code.

| Service | When the original request ran | Reply to the inquiry | Duplicate execution |
| --- | --- | --- | --- |
| Service 1 | Before the inquiry | Success | None reported |
| Service 2 | First ran while the inquiry was handled | Success | None reported |

Both services avoided a duplicate. The observed reply and execution count alone cannot establish what authority the service relied on. Timing alone also cannot establish that the inquiry caused execution.

## What to record in a follow-up test

Record the original request, whether its authority remains valid, the execution conditions, the incoming inquiry and the decision that authorized the first invocation. Keep an independent record of when the effect occurred and when the requester received the outcome.

- If the original authority still applies and all conditions hold, the application may independently proceed. The inquiry may prompt reassessment.
- If the original authority no longer applies and no other authority exists, treating the inquiry itself as permission would violate the proposed distinction.
- Test resubmission of the original request separately. It exercises the duplicate-prevention behavior described by [Kayode Elekula](https://mailarchive.ietf.org/arch/msg/agentproto/PT73J6nP_Fei6ym81Ep6I4Xjv8Y/).

These controls follow [Kumon’s clarification of scope](https://mailarchive.ietf.org/arch/msg/agentproto/jdLraa3HX9mC7KqosCCNKsQKIkU/). They are proposed checks, with no results claimed here.
