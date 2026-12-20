# 概要
このSkillは、ユーザーの作業開始時や朝イチのコマンド実行時に、完全ランダムな“謎のOS公式”風モーニングアラートを生成・表示します。主な目的は、日々の開発や作業の開始をユーモラスかつ元気に演出することです。

# 公式ドキュメント抜粋
- [notify2 (Linux)](https://pypi.org/project/notify2/)
- [win10toast (Windows)](https://pypi.org/project/win10toast/)
- [macOS osascript通知](https://developer.apple.com/library/archive/documentation/AppleScript/Conceptual/AppleScriptLangGuide/introduction/ASLR_intro.html)

# 利用例
- ターミナル起動直後に自動発動し、毎日違う通知で気分転換
- `/skills menu` から明示的に呼び出してチームメンバーの朝礼ネタに

# 注意点
- 実データやシステムには影響せず、通知履歴もローカル保存しません
- OSごとに通知APIが異なるため、Linux/Windows/macOSで動作確認済

# 設計方針
- メッセージは完全ランダム選択でバリエーションを担保
- 実害ゼロ・副作用ゼロ・笑いの副作用のみを目指し、環境やファイルに一切変更を加えません