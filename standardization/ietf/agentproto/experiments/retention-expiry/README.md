# What follows when the request record is gone?

[Overview](../../README.md) · [日本語](../../README.ja.md) · [Source notes](../../external-references.md)

## Hold expiry and identifier expiry

[Sascha Witaseck’s revised proposal](https://mailarchive.ietf.org/arch/msg/agentproto/HzOChuUk_VFDRD7fgz7zDUnSn_Y/) describes a 15-minute venue hold and a revised 24-hour identifier retention period. The [published test](https://github.com/saschawitaseck/venue-booking-mcp/blob/40a1cdb5dffe016d5cb6854ad8339b7438cc5ff0/test/mcp.test.ts#L157-L179) advances the clock by 15 minutes and one second. Its assertions check that the expired hold is recognized and a retry creates no new hold. The identifier still exists at that time.

[Darren Wright](https://mailarchive.ietf.org/arch/msg/agentproto/PhxbTQmDVIHQudQJO5CQApjNQyE/) raised the delegate’s difficulty in recognizing repeats after retention ends. [Ise (Shuichi Kumon)](https://mailarchive.ietf.org/arch/msg/agentproto/Rgrb_kJ7FJEx2v2BbGciEyAWT48/) asks what the caller can conclude if relevant records have disappeared.

## Inference example after record loss

Assume the caller sees no active hold, the identifier lookup no longer supplies a record and no other evidence distinguishes the histories.

| Possible history | Current observation | Was a hold ever created? |
| --- | --- | --- |
| The request never took effect. | No active hold | No |
| A hold was created and expired. | No active hold | Yes |
| A hold was created and later cancelled. | No active hold | Yes |

The caller sees the middle column. It cannot infer the last column from that observation. The operation’s execution status therefore remains unresolved for that caller. The same observation cannot establish that sending the request again is safe.

[Kayode Elekula’s subsequent B1-9 proposal](https://mailarchive.ietf.org/arch/msg/agentproto/Lg5yxmGGAm2dmXl_hlOeQQxQukY/) explicitly addresses both retention expiry and missing records. The caller can leave the question open without receiving an explicit status from the delegate.

The application decides whether to place a new hold. An independent record of creation or reliable evidence of non-execution could change the assessment. The table is a reasoning example, with no claim that the venue tests exercised all three histories after key removal.
