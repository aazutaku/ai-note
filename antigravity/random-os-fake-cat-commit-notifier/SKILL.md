---
name: random-os-fake-cat-commit-notifier
description: Gitのcommitイベントを検知し、毎回異なる猫の鳴き声メッセージをデスクトップ通知またはターミナルに表示します。commit, push, version, notify, cat, os, random, joke などのキーワードや、Git操作時に自動発動します。
---

# 機能概要
このSkillは、Gitリポジトリでcommit操作が行われるたびに、ランダムな猫の鳴き声（例：「にゃーん」「シャー！」「ごろごろ……」など）をデスクトップ通知またはターミナルに即時表示します。作業の合間にユーモラスな演出を加え、集中しすぎた作業や堅苦しい雰囲気を和らげます。commitごとに鳴き声が変化するため、単調な開発作業にも小さな驚きを提供します。

# 使い方
このSkillは、`git commit` コマンド実行時に自動で発動します。明示的な呼び出しは不要です。

- 明示呼び出し例: なし（自動発動）
- 暗黙発動キーワード例: commit, push, version, cat, notify, os, random, joke

# 出力例
```terminal
[Cat Notifier] にゃーん！
[Cat Notifier] シャー！
[Cat Notifier] ごろごろ……
[Cat Notifier] みゃっ！
[Cat Notifier] ふみふみ…
```

# 注意点
- 本Skillはジョーク用途です。CI/CDや本番環境リポジトリには導入しないでください。
- OSの通知機能（notify-send/macOS通知）を利用します。環境によってはターミナル出力のみとなります。
- 鳴き声リストはローカルファイルに保存されません。Skill本体で管理されます。
- 除外パス: .gitディレクトリやシステム管理領域には影響しません。

# 参考資料
- [notify2 Python公式ドキュメント](https://pypi.org/project/notify2/)
- [Git hooks 公式ドキュメント](https://git-scm.com/book/en/v2/Customizing-Git-Git-Hooks)
- references/design_notes.md も参照してください。