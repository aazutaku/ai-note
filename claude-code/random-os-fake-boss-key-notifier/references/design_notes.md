# 概要
このSkillは、作業中に“上司が来た！”と感じた瞬間に、業務用ダッシュボード風のフェイク通知を即座に画面表示することで、背後の作業内容をカモフラージュするジョークツールです。

# 公式ドキュメント抜粋
- [win10toast](https://github.com/jithurjacob/Windows-10-Toast-Notifications): Windows向け通知
- [notify2](https://pypi.org/project/notify2/): Linux向け通知
- [osascript](https://developer.apple.com/documentation/usernotifications): macOS通知

# 利用例
- ミーティング中や私用作業時に、即座に「AI業務進捗レポート」などの通知を表示し、画面を業務っぽく見せかける
- オフィスのジョーク文化やリモートワークの“お守り”として活用

# 注意点
- ジョーク用途限定。実際の業務監査やセキュリティ用途には絶対に使わないこと
- 通知履歴はプロセスメモリのみ。永続保存やネット送信は行わない
- OS標準APIのみ利用し、他アプリの通知や動作を妨げない設計

# 設計方針
- OSごとに最適な通知APIを選択し、クロスプラットフォームで動作
- 通知タイトル・内容はテンプレートからランダム生成。今後カスタム追加も拡張可能
- 軽量・高速な即時表示を重視