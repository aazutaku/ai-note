# 概要
このSkillは、Gitのcommit時に開発者の気分転換やチームの雰囲気向上を目的としたジョーク系通知ツールです。毎回異なる運勢・ラッキーアイテム・開運言語を組み合わせて、コミット作業にユーモアを添えます。

# 公式ドキュメント抜粋
- notify-send: Linuxデスクトップ通知の標準コマンド。https://specifications.freedesktop.org/notification-spec/latest/
- osascript: macOSのAppleScript実行コマンド。https://developer.apple.com/library/archive/documentation/AppleScript/Conceptual/AppleScriptLangGuide/introduction/ASLR_intro.html
- plyer: クロスプラットフォームなPython通知ライブラリ。https://plyer.readthedocs.io/en/latest/

# 利用例
- Gitのpost-commitフックに `python os_fortune_teller.py log` を登録することで、コミットごとに占い通知が自動表示されます。
- ターミナルから `python os_fortune_teller.py list` で過去の占い履歴を確認可能。

# 注意点
- 本番環境やCI/CDには絶対に導入しないでください。
- 通知内容は完全ランダムで、実用性や再現性はありません。
- plyer未インストール時は標準出力のみとなります。

# 設計方針
- ローカル環境のみで動作し、外部送信や記録は一切行いません。
- コードは100行以上で、CLIサブコマンド・履歴保存・通知機能を備えています。