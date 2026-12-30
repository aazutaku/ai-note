# 概要
random-os-fake-zen-gong-notifierは、開発者の作業空間に“禅の鐘”を擬似的に鳴らし、集中力のリセットやユーモアを提供するSkillです。OSごとの通知APIやサウンド再生方法を自動判別し、ユーザー体験を損なわない設計としています。

# 公式ドキュメント抜粋
- [notify-send (Linux)](https://specifications.freedesktop.org/notification-spec/notification-spec-latest.html)
- [osascript (macOS)](https://ss64.com/osx/osascript.html)
- [win10toast (Windows)](https://github.com/jithurjacob/Windows-10-Toast-Notifications)

# 利用例
- 長時間のコーディング中に定期的な休憩を促す
- チームのチャットやCI/CDパイプラインの合間にユーモアを挿入
- ターミナル作業のリセットや集中の切り替え時に利用

# 注意点
- 通知が連続発動しないよう、最終通知時刻をホームディレクトリに記録します
- サウンド再生は環境依存であり、再生できない場合はテキストベルや端末出力にフォールバックします
- ログや個人情報は一切保存せず、セキュリティリスクを最小化

# 設計方針
- OSごとの通知・サウンドAPIを自動で判別
- フレーズは拡張可能で、今後外部API連携も検討
- Skill本体はCLIサブコマンド形式で汎用性を確保