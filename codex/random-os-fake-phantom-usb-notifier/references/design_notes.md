# 概要
このSkillは「現実にはあり得ないUSBデバイス通知」をランダム生成し、デスクトップ通知またはターミナル出力で演出することを目的としています。日常作業にカオスな要素を加え、現実逃避や軽いジョーク用途を想定します。

# 公式ドキュメント抜粋
- plyer: https://plyer.readthedocs.io/en/latest/
- Python argparse: https://docs.python.org/ja/3/library/argparse.html

# 利用例
- `/skills menu` から明示呼び出し
- ターミナルで `python phantom_usb_notifier.py log -n 3` で3回通知
- チームミーティング中に「USB通知」話題で自動発動

# 注意点
- OSの通知APIは環境依存（Linux, macOS, Windowsで動作確認済み）
- 実在のデバイス通知と混同しないよう、架空であることを強調
- ログ保存や履歴管理は未実装

# 設計方針
- デバイス名・通知文は毎回ランダム生成
- デスクトップ通知が利用不可の場合は必ずターミナル出力
- エラー時もユーザーに明示的に通知