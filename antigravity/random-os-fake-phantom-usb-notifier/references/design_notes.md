# 概要
このSkillは、OSの実際の通知API（plyer経由）やターミナル出力を活用し、完全に架空のUSBデバイス通知をランダム生成します。現実のUSB管理やOSイベントには一切影響しません。

# 公式ドキュメント抜粋
- plyer: https://github.com/kivy/plyer
- Python argparse: https://docs.python.org/ja/3/library/argparse.html

# 利用例
- "python phantom_usb_notifier.py notify" で1回架空通知を発生。
- "python phantom_usb_notifier.py demo" で5秒ごとに3回ランダム通知。
- "python phantom_usb_notifier.py list -n 10" で候補一覧。

# 注意点
plyer未導入環境ではターミナル出力のみとなります。通知内容は完全にランダム生成され、実際のデバイスやファイルシステムには影響しません。

# 設計方針
- ユーザーが本物のUSB通知と混同しないよう、通知文面やprefixに「架空」「幻」など明示的なワードを付与。
- 毎回異なるデバイス名と説明を組み合わせてカオス感を演出。
- OS通知APIはplyerでクロスプラットフォーム対応。
