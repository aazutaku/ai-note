# 概要
このSkillは、作業現場に一瞬のカオスやユーモアを提供するため、現実には何も起きない“祭り通知”をランダムで表示する設計です。通知は全て演出であり、実際のファイルや環境には影響しません。

# 公式ドキュメント抜粋
- Python標準の `os`, `platform`, `random`, `argparse` などを利用。
- デスクトップ通知は `osascript` (macOS), `notify-send` (Linux), `win10toast` (Windows) を使用。

# 利用例
- `/random-os-fake-desktop-festival-alert` で即時通知
- CLI: `python festival_alert.py alert` や `python festival_alert.py watch`
- 履歴閲覧: `python festival_alert.py log --limit 5`

# 注意点
- 通知は演出のみ。実際のファイルや設定は一切変更されません。
- Linux/macOSで通知機能がない場合は標準出力のみ。
- Windowsは `win10toast` が必要（pipで導入可）。

# 設計方針
- 極力副作用を排除し、安心して遊べる演出Skillを目指しました。
- 履歴管理やキーワード監視も付属し、実用性と遊び心を両立しています。