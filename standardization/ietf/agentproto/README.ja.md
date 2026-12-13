# AgentProto B1｜中断した操作の結果をどう確認するか

[English](README.md) · [公開投稿の時系列](timeline.md) · [論点と貢献者](contributions.md) · [草案・試験資料](external-references.md) · [未決の論点](open-questions.md)

**M-Anchor プロジェクトの独自の研究記録です。** 2026年12月8日から13日までの公開投稿30件を選んで収録しています（UTC）。[Arjun Garg 氏のまとめ](https://mailarchive.ietf.org/arch/msg/agentproto/RcSc664frBAEoJYmxnDJIt6tEFs/)、[伊瀬の返信（署名は Ise (Shuichi Kumon)）](https://mailarchive.ietf.org/arch/msg/agentproto/rU9Hv1JOMFDBZVYK18CdMdsoE14/)、13日23時04分（日本時間14日8時04分）の[Kayode Elekula 氏による B1-9 文案](https://mailarchive.ietf.org/arch/msg/agentproto/Lg5yxmGGAm2dmXl_hlOeQQxQukY/)を含みます。参加者の提案や観察を整理したもので、作業部会の合意や M-Anchor の採用を示すものではありません。

## ホテル予約の例

予約は成立したものの、確認応答が届きませんでした。その後、A と B が同じ予約について照会し、中継者は二つの照会と応答の対応を示す記録を失いました。予約結果を取得できるのは A だけです。

ここで A が改めて照会し、新しい応答が今回の照会と元の予約操作の両方に確実に結び付くとします。A は予約結果を確認でき、B に予約情報は渡りません。一方、新しい応答に過去の対応を示す証拠がなければ、以前の二つの応答がそれぞれどの照会に対するものだったかは未決のままです。

これは**回復に成功したと判断できる条件を示す試験案**です。全体を「解決済み」の一項目にまとめると、何が未決かが失われます。[伊瀬の提案](https://mailarchive.ietf.org/arch/msg/agentproto/7CaAzLnqcB4sbCzdr-ggy63bjFY/)、[Andrii Akhtanin 氏による期待結果](https://mailarchive.ietf.org/arch/msg/agentproto/PdY9Sgpwk11k-APm48jyO5yFYSs/)、[伊瀬の応答](https://mailarchive.ietf.org/arch/msg/agentproto/cCsTAgjxG3Ds8pVxmPqePBtCmjk/)を参照してください。

## 観察できた事実と、そこから判断できる範囲

| 観察できた事実 | 追加の証拠がなければ判断できないこと |
| --- | --- |
| チェックポイントで承認された | 操作が実行されたか。要求者が結果を受け取ったか。 |
| 結果取得の照会が拒否された | 拒否だけでは元の操作が実行されたか判断できない。[伊瀬の補足](https://mailarchive.ietf.org/arch/msg/agentproto/rU9Hv1JOMFDBZVYK18CdMdsoE14/)によれば、ほかの信頼できる証拠で確定した実行状態は、その拒否だけでは覆らない。 |
| 新しい照会で予約結果を確認できた | 以前の応答がそれぞれどの照会に対応するか。 |
| 予約が1件存在する | 予約処理が何回呼び出されたか。 |
| 要求の記録が残っていない | 元の操作が実行されたか。同じ要求を安全に再送できるか。[Elekula 氏の B1-9 案](https://mailarchive.ietf.org/arch/msg/agentproto/Lg5yxmGGAm2dmXl_hlOeQQxQukY/)はこの両方を扱っている。 |

## 実施済みの試験と、提案段階の事例

| 事例 | 公開資料で確認できる範囲 |
| --- | --- |
| [照会と実行](experiments/inquiry-vs-execution/README.md) | 伊瀬が二つのサービスを比較したシミュレーションを報告。 |
| [結果の回復](experiments/outcome-recovery/README.md) | 二者によるホテル照会は試験案。個々の条件を扱った別の実装試験がある。 |
| [応答と照会の対応](experiments/correlation-loss/README.md) | Radiolaria が訓練用銀行と厨房の記録で応答の入れ替えを検証。中継者が対応表を失う状況は試験案。 |
| [識別子の保持期限](experiments/retention-expiry/README.md) | 保持期間後に何を推論できるかを考える例。参照した会場の試験では、仮押さえの失効後も識別子が残っている。 |

## M-Anchor との関係

一つの事実が確定したとき、別の問いに残った未決をどのように記録するか。ホテルの例では、予約の結果、過去の応答と照会の対応関係、次に行為する権限を一つずつ評価できます。この読み方は M-Anchor 側の研究上の解釈です。

公開資料の要約と翻訳には AI を利用しました。発言の帰属と技術的な範囲は、リンク先の原資料を参照してください。
