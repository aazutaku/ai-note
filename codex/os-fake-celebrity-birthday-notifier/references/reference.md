# 概要
このSkillは、作業中に“謎のOS公式・有名人の誕生日”を突発的に通知し、ユーザー体験に遊び心と適度な違和感を与えることを目的としています。現実・架空を問わない多様な有名人名とメッセージテンプレートを組み合わせ、毎回異なる通知を生成します。

# 公式ドキュメント抜粋
- Linux通知: `notify-send` (https://man7.org/linux/man-pages/man1/notify-send.1.html)
- macOS通知: `osascript` (https://developer.apple.com/library/archive/documentation/AppleScript/Conceptual/AppleScriptLangGuide/introduction/ASLR_intro.html)

# 利用例
- 長時間作業時のリフレッシュや、集中力のリセットタイミングの演出
- チーム開発中の“和み”要素として導入

# 注意点
- 通知内容は完全なフィクションであり、実在の人物・団体・製品とは無関係です。
- デスクトップ通知はOS依存のため、未対応環境ではターミナル出力のみとなります。

# 設計方針
- 通知間隔はランダムかつ制御可能で、作業を妨げすぎない設計
- 履歴・集計機能によるユーザーの“振り返り”や話題提供も重視
- シンプルなCLIサブコマンドで柔軟に利用可能