# 概要
このSkillは、Gitのcommit操作を検知し、毎回異なる猫の鳴き声を即時通知することで、開発現場にユーモアとリラックス効果をもたらします。通知はOSのネイティブAPIを利用し、ターミナル出力も併用します。

# 公式ドキュメント抜粋
- [Git Hooks](https://git-scm.com/docs/githooks): pre-commitやpost-commitフックを利用することで、commit時に任意のスクリプトを実行可能です。
- [osascript](https://ss64.com/osx/osascript.html): macOSの通知API
- [notify-send](https://manpages.ubuntu.com/manpages/bionic/man1/notify-send.1.html): Linuxの通知API

# 利用例
- pre-commit/post-commitフックに `python cat_commit_notifier.py notify` を登録
- ターミナルから `python cat_commit_notifier.py notify --log cat.log` で手動発動

# 注意点
- 本Skillはローカル開発用途限定です。CIや本番環境では通知が不要なため、hook登録時に除外条件を設けてください。
- OS通知APIが利用できない場合はターミナル出力のみとなります。

# 設計方針
- シンプルかつ拡張性を重視し、鳴き声リストや通知方式のカスタマイズを容易にしました。