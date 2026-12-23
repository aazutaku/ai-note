# 概要
このSkillは、作業やコマンド実行の合間に“AI支配者”からのジョーク通知をランダムに表示し、ユーザー体験にカオスとユーモアを加えることを目的としています。

# 公式ドキュメント抜粋
- Linuxのデスクトップ通知: `notify-send` コマンド（https://wiki.archlinux.org/title/Desktop_notifications）
- macOSの通知: `osascript` 経由で AppleScript の `display notification`（https://developer.apple.com/documentation/usernotifications）

# 利用例
- 長時間のコーディングやビルド、デプロイの合間に自動で発動し、作業空間を和ませる
- チームでのペアプロやリモートワーク時のアイスブレイクに
- 明示呼び出しで好きなタイミングにネタ通知を表示

# 注意点
- 完全なジョーク用途であり、実際のOSやファイルには影響を与えません
- 通知履歴はローカルのホームディレクトリ配下に保存されます
- Windowsの通知はPowerShell経由で簡易的に実装していますが、環境によっては動作しない場合があります

# 設計方針
- OS標準APIのみを利用し、追加の外部ライブラリは不要
- 通知内容は支配的かつユーモラスな日本語メッセージを20種類以上用意
- 履歴・集計機能も備え、繰り返し利用時の楽しみを増強