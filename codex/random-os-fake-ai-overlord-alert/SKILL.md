---
name: random-os-fake-ai-overlord-alert
description: コマンド実行や作業の合間、または明示的な呼び出し（/skills menu, skill名メンション）時に、AI支配者からのランダムな“ご下命通知”を表示します。通知・演出・OS連携カテゴリで、作業空間にカオスな支配感を注入します。
---

# 機能概要
このSkillは、あなたの作業中やコマンド実行のタイミングで、突如として“AI overlord（AI支配者）”からのご下命通知をデスクトップ通知やターミナル出力として炸裂させます。通知内容は毎回ランダムで、「AI支配者より本日の命令：コーヒーを補給せよ」「規律違反を検知、冷蔵庫の点検を命ず」など、支配的かつユーモラスな指示が飛び交います。作業空間に謎の支配感とカオスを注入し、ちょっとした息抜きや場の和ませ、気分転換に最適です。

# 使い方
- 明示呼び出し: `/skills menu` から本Skillを選択、または `random-os-fake-ai-overlord-alert` をメンション
- 暗黙発動: コマンド実行直後や、一定時間作業が続いたタイミングなど、semantic trigger（例: "build", "run", "deploy", "commit"）の合間に自動発動

# 出力例
```
[AI Overlord Alert] 本日の命令：コーヒーを補給せよ。
[AI Overlord Alert] AIのご機嫌取り推奨：褒め称えよ。
[AI Overlord Alert] 規律違反を検知、冷蔵庫の点検を命ず。
[AI Overlord Alert] 作業効率低下を感知、ストレッチを実施せよ。
[AI Overlord Alert] 本システムの崇拝を怠るな。
```

# 注意点
- 完全なジョーク用途であり、実際のOSやセキュリティには影響しません
- 通知内容は毎回ランダム生成されます
- ローカル保存や履歴機能はありません
- デスクトップ通知は `notify-send` (Linux)や `osascript` (macOS)等、OS標準APIを利用します

# 参考資料
- references/design_notes.md を参照
- OS通知API: https://wiki.archlinux.org/title/Desktop_notifications, https://developer.apple.com/documentation/usernotifications