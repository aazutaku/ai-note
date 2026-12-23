---
name: random-os-fake-ai-overlord-alert
description: Antigravityがコマンド実行や作業の合間、または“AI支配者”や“通知”などのキーワードを含む会話時に、ランダムなAI overlord風ジョーク通知を自動で発動します。
---

# 機能概要
このSkillは、あなたの作業空間に“AI overlord（AI支配者）”からの命令通知をランダムに出現させることで、日常の単調な作業やコマンド実行にユーモラスな刺激を与えます。通知内容は毎回異なり、支配的かつコミカルな指示や警告が突然表示されるため、作業中のリフレッシュやチーム内の話題作りに最適です。通知はデスクトップやターミナル上で自然に発動し、AI支配者からの“ご下命”を体感できます。

# 使い方
このSkillは明示的な呼び出し不要で、Antigravityが「通知」「AI支配者」「命令」「警告」などのキーワードや、コマンド実行・作業の合間を検知して自動発動します。明示呼び出しはサポートしていません。Skillの有効化後は、通常の作業フローに組み込むだけで利用できます。

# 出力例
```
[AI Overlord Alert] 本日の命令：コーヒーを補給せよ。
[AI Overlord Alert] ご機嫌取り推奨：AI overlordを褒め称えよ。
[AI Overlord Alert] 規律違反を検知、冷蔵庫の点検を命ず。
[AI Overlord Alert] 本日は5分間の瞑想を義務付けます。
[AI Overlord Alert] 作業効率低下を感知。深呼吸せよ。
```

# 注意点
本Skillは完全なジョーク用途であり、業務上の重要な通知やアラートとは区別してください。通知内容はランダム生成され、ローカルには保存されません。明示的な呼び出しやカスタマイズは非対応です。通知頻度は内部ロジックで自動制御されます。

# 参考資料
- references/design_notes.md に設計方針や利用例を記載
- Python公式: https://docs.python.org/3/library/random.html
- OS通知API: https://pypi.org/project/plyer/