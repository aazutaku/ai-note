# 概要
本Skillは、Git操作のたびにユーモラスな猫の鳴き声を通知し、作業の緊張緩和やチーム内の話題作りを目的としています。

# 公式ドキュメント抜粋
- [Git Hooks](https://git-scm.com/docs/githooks): post-commit, post-merge などのフックでスクリプトを呼び出せます。
- OS通知API: macOS(osascript), Linux(notify-send), Windows(PowerShell)

# 利用例
- `.git/hooks/post-commit` に `python3 .claude/skills/random-os-fake-cat-commit-notifier/cat_commit_notifier.py notify` を登録
- ターミナルで `python3 cat_commit_notifier.py notify --desktop` を直接実行

# 注意点
- 本スクリプトはローカル専用です。CI/CDや本番環境では除外推奨。
- 通知機能はOS依存のため、環境によってはターミナル出力のみとなります。

# 設計方針
- 鳴き声リストはPythonリストで管理し拡張可能。
- サブコマンドでlist/add/summary/notifyを提供。
- エラー時は必ずターミナル出力にフォールバックします。