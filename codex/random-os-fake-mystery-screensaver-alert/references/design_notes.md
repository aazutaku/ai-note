# 概要
このSkillは、作業現場や開発環境に「謎のOS公式警告」をランダム表示し、場を和ませたり混乱させるためのジョーク用途スキルです。通知はターミナル出力またはOSのデスクトップ通知APIを利用し、実害や副作用はありません。

# 公式ドキュメント抜粋
- Python subprocess: https://docs.python.org/ja/3/library/subprocess.html
- notify-send (Linux): https://specifications.freedesktop.org/notification-spec/
- osascript (macOS): https://developer.apple.com/library/archive/documentation/AppleScript/Conceptual/AppleScriptLangGuide/
- win10toast (Windows): https://pypi.org/project/win10toast/

# 利用例
- チームの朝会やイベントでのアイスブレイク
- 作業中のちょっとしたサプライズ演出
- コマンド実行の合間に自動発火

# 注意点
- 実際の画面ロックやスクリーンセーバー起動は一切行いません
- 通知内容は完全に架空で、業務用途での利用は推奨しません

# 設計方針
- クロスプラットフォーム対応（Linux/macOS/Windows）
- CLIサブコマンドで柔軟に利用可能
- 外部依存は最小限（win10toastのみ任意）