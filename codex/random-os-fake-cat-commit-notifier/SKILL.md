---
name: random-os-fake-cat-commit-notifier
description: このSkillは、Gitでcommit操作が行われた際に毎回異なる猫の鳴き声をデスクトップ通知またはターミナル出力で即時表示します。commitやpushなどのバージョン管理操作時、あるいは'/skills menu'やスキル名で明示的に呼び出された場合に発動します。
---

# 機能概要
random-os-fake-cat-commit-notifierは、Gitリポジトリでcommit操作が実行されるたびに、完全ランダムな猫の鳴き声（例：「にゃーん」「シャー！」「ごろごろ……」など）をデスクトップ通知またはターミナルに即時表示します。作業の緊張感を和らげ、コミット作業に遊び心を加えることで、集中力の暴走やマンネリ化を防止します。特にオフィスやチーム開発環境での利用時は、周囲の注目も集めるユーモア要素となります。

# 使い方
- 明示呼び出し: `/skills menu` から本Skillを選択、または `$ random-os-fake-cat-commit-notifier` をターミナルで実行
- 暗黙発動: `git commit`、`git commit -m`、`git push` などのコマンド実行時に自動発動（pre-commit hookやCodexのcommit検知機能と連携）

# 出力例
```
$ git commit -m "fix: typo"
[main 9f1e2b3] fix: typo
 1 file changed, 1 insertion(+), 1 deletion(-)
🐾 OS公式猫: 「シャー！」

$ git commit -m "add tests"
[main 1a2b3c4] add tests
 2 files changed, 10 insertions(+)
🐾 OS公式猫: 「ごろごろ……」
```

# 注意点
- 本Skillはローカル環境でのみ動作します。CIや本番環境への混入を避けてください。
- 通知機能はOSの通知API（macOS:osascript, Linux:notify-send, Windows:toast）を利用します。環境により通知が表示されない場合があります。
- 鳴き声リストはカスタマイズ可能ですが、過度な連続通知にはご注意ください。

# 参考資料
- [Git Hooks 公式ドキュメント](https://git-scm.com/docs/githooks)
- references/design_notes.md 参照