# 概要
このSkillは、作業中やコマンド実行の合間に、古今東西の詩人や“謎のOS公式”からの警句・詩文をランダムに通知することで、日常のコーディングに文学的な刺激とユーモアを加えることを目的としています。

# 公式ドキュメント抜粋
- Python subprocess: https://docs.python.org/3/library/subprocess.html
- notify-send (Linux): https://specifications.freedesktop.org/notification-spec/latest/
- osascript (macOS): https://developer.apple.com/library/archive/documentation/AppleScript/Conceptual/AppleScriptLangGuide/introduction/ASLR_intro.html

# 利用例
- 長時間のビルドやテストの合間に、シュールな詩文で気分転換
- チーム作業時の話題作りやアイスブレイク
- ターミナルやデスクトップ通知の演出デモ

# 注意点
- 通知内容は完全にランダム生成されます。
- OS通知は環境依存で、Linux/macOS/Windowsに対応していますが、設定や権限によっては表示されない場合があります。
- ログや履歴は保存されません。

# 設計方針
- 実用性よりも文学的カオスとユーモアを重視
- OS/ターミナル両対応で、どちらか一方のみでも動作
- コマンドラインから明示呼び出し、または作業フロー内での自動発火に対応