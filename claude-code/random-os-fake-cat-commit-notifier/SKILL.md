---
name: random-os-fake-cat-commit-notifier
description: このSkillは、Gitでcommit操作が行われるたびに、毎回異なる“猫の鳴き声”をデスクトップ通知やターミナル出力で即時表示します。commitやpush、/random-os-fake-cat-commit-notifier 明示呼び出し時に発動します。
---

# 機能概要
このSkillは、Gitリポジトリでcommit操作が実行されるたびに、完全ランダムな猫の鳴き声（例:「にゃーん」「シャー！」「ごろごろ……」）をデスクトップ通知またはターミナル出力で即座に表示します。作業の緊張感を和らげ、日常のcommitにユーモアを加えることで、集中力の暴走や現実逃避を防止することが目的です。

# 使い方
- 明示呼び出し例: `/random-os-fake-cat-commit-notifier` をターミナルで実行
- 暗黙発動例: `git commit`や`git push`などのGit操作時に自動で発動
- インストール後、Gitのフック（post-commit/post-merge等）にスクリプトを登録することで自動化できます

# 出力例
```
[Cat Commit Notifier] 猫が鳴きました: 「ごろごろ……」
[Cat Commit Notifier] 猫が鳴きました: 「にゃーん」
[Cat Commit Notifier] 猫が鳴きました: 「シャー！」
[Cat Commit Notifier] 猫が鳴きました: 「ふみふみ」
[Cat Commit Notifier] 猫が鳴きました: 「みゃあ」
```

# 注意点
- 本Skillはローカル環境専用です。CI/CDや本番環境への混入を防ぐため、除外パスや環境変数による無効化が推奨されます。
- 通知機能はOS依存です（Linux/macOS: notify-send/osascript、Windows: PowerShell通知）。
- 鳴き声リストはカスタマイズ可能です。

# 参考資料
- [Git Hooks 公式ドキュメント](https://git-scm.com/docs/githooks)
- references/design_notes.md 参照