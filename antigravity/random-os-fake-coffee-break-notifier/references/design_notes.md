# 概要
本Skillは、作業中のユーザーに対し、OS公式を装ったコーヒーブレイク推奨通知を自動・ランダムに表示することで、集中しすぎによる疲労や単調さを和らげるユーモア演出を提供します。

# 公式ドキュメント抜粋
- Python subprocess: https://docs.python.org/ja/3/library/subprocess.html
- Windows Toast通知: https://learn.microsoft.com/en-us/windows/uwp/design/shell/tiles-and-notifications/
- Linux notify-send: https://specifications.freedesktop.org/notification-spec/latest/

# 利用例
- 長時間のコーディングやデスクワーク中に、作業環境へシュールな休憩通知を自動挿入
- チームのSlackやチャットに通知履歴を転送し、話題作りやリフレッシュのきっかけに

# 注意点
- 通知内容は完全ランダムで、実用性よりも遊び心を優先しています
- OSの通知APIが利用不可な環境では標準出力にフォールバックします
- 履歴ファイルはユーザーのホームディレクトリに保存されます

# 設計方針
- クロスプラットフォーム対応（macOS, Linux, Windows）
- 環境構築不要、即動作
- 他Skillとの競合を避けるため、通知タイミングや内容はシンプルに制御