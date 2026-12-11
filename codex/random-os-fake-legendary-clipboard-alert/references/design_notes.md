# 概要
このSkillは、コピペやクリップボード操作を神話的イベントに昇華することで、日常作業にユーモアと驚きを与える演出系ツールです。通知は毎回ランダムな神話風メッセージで、作業の単調さを和らげます。

# 公式ドキュメント抜粋
- [Python subprocess](https://docs.python.org/3/library/subprocess.html): OSコマンド呼び出しで通知APIを利用
- [plyer通知API](https://github.com/kivy/plyer): クロスプラットフォーム通知

# 利用例
- 明示的に `/skills random-os-fake-legendary-clipboard-alert trigger` を実行
- チャットやスクリプト内で `copy` や `clipboard` などのキーワードを検知し自動発火
- ログ機能で過去の伝説通知履歴を確認

# 注意点
- 実際のクリップボード内容やファイルには一切影響しません
- 通知は一時的な表示のみで、システムやユーザーデータを変更しません

# 設計方針
- OS依存の通知APIを自動判別し、plyerがなければ標準コマンドで代替
- 100%安全・非破壊で、ジョーク枠として安心して利用可能
- ログやサマリー機能で発火履歴も追跡可能