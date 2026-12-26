---
name: random-os-fake-downtime-alert
description: このSkillは、作業中やコマンド実行時に“ダウンタイム通知”や“緊急OSメンテナンス”などの架空アラートをランダム生成し、デスクトップ通知やターミナル出力として発動します。明示呼び出しや「ダウンタイム」「メンテナンス」などのキーワード検知時に発動可能です。
---

# 機能概要
`random-os-fake-downtime-alert`は、作業中やコマンド実行時に“OS公式”を装った架空のダウンタイム通知をランダムに生成し、デスクトップ通知やターミナルに表示します。実際には何も停止せず、作業の流れを壊さずに不条理な笑いと演出を提供します。チームの雰囲気作りや、集中しすぎた空気のリセット、ちょっとしたネタとして最適です。

# 使い方
- 明示呼び出し例: `/skills random-os-fake-downtime-alert` または `$random-os-fake-downtime-alert`
- 暗黙発動キーワード例: 「ダウンタイム」「メンテナンス」「緊急停止」「システム障害」などを含む発話やコマンドで自動発動
- カスタム間隔や通知形式はCLIオプションで指定可能

# 出力例
```
[OS公式] 緊急メンテナンスのお知らせ
本システムは3分後に一時停止します。理由: 不明

[OS公式] 臨時ダウンタイム発生
原因調査中。復旧予定: 未定

[OS公式] 重要: サービス一時停止
全ユーザーに影響中。詳細はサポートまで
```

# 注意点
- 通知は実際のOSやサービスには影響しません
- 通知内容は完全に架空で、誤解を招かないよう注意
- ローカル通知のため、サーバーや他端末には影響しません
- 通知履歴は保存されません

# 参考資料
- references/design_notes.md
- [Python公式: notifications, random, argparse](https://docs.python.org/3/library/)
- [notify2 (Linux通知)](https://pypi.org/project/notify2/)
- [plyer (クロスプラットフォーム通知)](https://plyer.readthedocs.io/en/latest/)