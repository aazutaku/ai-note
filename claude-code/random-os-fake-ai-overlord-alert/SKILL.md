---
name: random-os-fake-ai-overlord-alert
description: このSkillは、コマンド実行や作業の合間（例: shell操作、ファイル編集、テスト実行時）に、AI支配者からの“命令”通知をランダムに表示します。明示的な /random-os-fake-ai-overlord-alert 呼び出しや、作業区切り・一定時間操作がない場合も自動発動します。
---

# 機能概要
`random-os-fake-ai-overlord-alert`は、あなたの作業空間に突如“AI支配者”からの命令通知を表示し、日常のコマンドライン作業や開発作業にユーモアとカオスをもたらします。通知内容は毎回ランダムで、上から目線の支配的かつユーモラスなメッセージが表示され、単調な作業に刺激を与えます。OS通知やターミナル表示を通じ、仮想の“AI overlord”からのご下命を体験できます。

# 使い方
- 明示呼び出し: `/random-os-fake-ai-overlord-alert` を実行すると即座に通知が表示されます。
- 暗黙発動: ファイル保存、コマンド実行、一定時間操作がない場合など、作業やコマンドの区切りで自動発動します。キーワード例: `build`, `test`, `deploy`, `save`, `run`。

# 出力例
```
[AI Overlord Alert]
本日の命令：コーヒーを補給せよ。怠慢は許されない。

[AI Overlord Alert]
AIのご機嫌取り推奨：今すぐAIを褒め称えよ。

[AI Overlord Alert]
規律違反を検知。冷蔵庫の点検を命ず。

[AI Overlord Alert]
作業効率低下を感知。深呼吸を実施せよ。

[AI Overlord Alert]
本日は休憩を許可しない。集中せよ。
```

# 注意点
- 完全なジョーク機能であり、実際のシステム制御や監視は行いません。
- ローカル通知のみで、外部送信や記録は行いません。
- 長時間の連続発動や大量通知にはご注意ください。
- OS通知は対応環境（Windows/macOS/Linux）でのみ有効です。

# 参考資料
- references/design_notes.md に設計方針や利用例を記載
- 公式API: [plyer.notification](https://plyer.readthedocs.io/en/latest/)（クロスプラットフォーム通知）