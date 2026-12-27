# 概要
このSkillはGitコミット時の体験をエンタメ化するため、毎回異なる運勢・ラッキーアイテム・謎コードをランダム生成し、ターミナルやデスクトップ通知で表示します。開発現場の雰囲気を和らげることが主目的です。

# 公式ドキュメント抜粋
- [fortune(6) Linux man page](https://man7.org/linux/man-pages/man6/fortune.6.html): UNIX系のジョークコマンドに着想
- [notify2](https://pypi.org/project/notify2/): Pythonでのデスクトップ通知

# 利用例
- Gitのpost-commitフックに `python commit_fortune_teller.py run` を登録
- CLIから `python commit_fortune_teller.py summary` で運勢集計

# 注意点
- 本Skillは完全なジョーク用途。生産・本番環境での利用は推奨しません
- ログはローカルホームディレクトリにのみ保存され、外部送信はありません

# 設計方針
- 運勢やラッキー要素は毎回ランダム生成
- ログ・集計・通知機能を分離し、拡張性を確保
- 通知ライブラリ未導入でもターミナル出力で十分楽しめます