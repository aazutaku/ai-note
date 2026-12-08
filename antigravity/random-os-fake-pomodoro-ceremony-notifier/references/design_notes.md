# 概要
このSkillは、ポモドーロタイマーの開始・中断・終了などのイベントに連動し、OSの通知機能やターミナルに壮大かつ意味不明な儀式通知をランダムで発動することを目的としています。通知文は完全にネタ枠で、開発現場や自宅の作業空間に笑いとカオスをもたらします。

# 公式ドキュメント抜粋
- [plyer通知ライブラリ](https://pypi.org/project/plyer/)
- [notify-send (Linux)](https://specifications.freedesktop.org/notification-spec/latest/)
- [macOS通知 (osascript)](https://developer.apple.com/library/archive/documentation/AppleScript/Conceptual/AppleScriptLangGuide/introduction/ASLR_intro.html)

# 利用例
- タイマー開始時に「今よりトマト儀式を執り行う！」と通知
- 休憩時に「休息の刻を迎えよ、勇者よ」などがOS通知やターミナルに表示

# 注意点
- 通知文は完全にランダム生成で、実用性はありません
- 履歴保存や詳細なログ機能はありません
- 職場利用時は空気を読みましょう

# 設計方針
- OSごとに標準的な通知APIのみを利用
- サブコマンド形式で柔軟な呼び出しが可能
- 追加の依存は最小限（Windowsのみwin10toastが必要）
- 冗長な履歴管理や設定ファイルは排除し、演出特化