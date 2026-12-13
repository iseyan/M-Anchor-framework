# Can a caller recover the outcome while old replies remain unmatched?

[Overview](../../README.md) · [日本語](../../README.ja.md) · [Source notes](../../external-references.md)

**Status.** Proposed hotel scenario from [Ise (Shuichi Kumon)](https://mailarchive.ietf.org/arch/msg/agentproto/7CaAzLnqcB4sbCzdr-ggy63bjFY/) and [Akhtanin](https://mailarchive.ietf.org/arch/msg/agentproto/PdY9Sgpwk11k-APm48jyO5yFYSs/). The expected observations below are criteria for a test. No execution of this complete scenario is reported here.

## Preconditions

1. A booking completed. The original operation remains identifiable.
2. Two earlier replies can no longer be reliably matched to their inquiries. No surviving evidence resolves those links.
3. Caller A may retrieve the booking outcome. Caller B lacks that permission.
4. A sends a fresh inquiry. Its successful reply can be matched both to the new inquiry and to the original booking. It supplies no evidence about the two older associations.

## Expected observations

| Question | Expected observation |
| --- | --- |
| What can A learn? | The result of the original booking. |
| What does B receive? | No booking data. |
| Which earlier reply answered which earlier inquiry? | Both associations remain unresolved. |
| What new instruction or authority does the fresh inquiry grant? | None to book or repeat the booking. |

## Additional controls proposed in this record

- Keep a valid reply to the fresh inquiry but remove the reliable link to the original operation. The test must then withhold a finding of successful recovery for that operation unless other evidence supplies the missing link.
- Deny an inquiry before the requester has learned the outcome. Then repeat the denial with a previously established outcome available to the requester. The denial resolves the question of access in both cases. Only the first case still lacks evidence of the outcome. See [Kumon’s clarification](https://mailarchive.ietf.org/arch/msg/agentproto/rU9Hv1JOMFDBZVYK18CdMdsoE14/).
- Compare one booking invocation with two invocations where the second returns the existing booking. Observing one reservation fits both histories. See [the example concerning invocation count](https://mailarchive.ietf.org/arch/msg/agentproto/nuzK_P3M_tXcvYbO9ACbOXimR_U/).

The [mailbox tests](https://github.com/jdieselny/aix-core/blob/3c79e07756bd02d9af25e3fa430d34c98e10b421/tests/test_agentproto_lora_idempotent.py#L1104-L1242) cover narrower authorization and correlation cases. The [recorded reply swap](../correlation-loss/README.md) uses different services.
