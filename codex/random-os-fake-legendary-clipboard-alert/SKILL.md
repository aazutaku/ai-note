---
name: random-os-fake-legendary-clipboard-alert
description: このSkillは、コピーやクリップボード関連の操作・会話・コマンド（例: copy, clipboard, Ctrl+C, paste, buffer, selection）が出現した際、または明示的に呼び出された場合に発動します。通知は毎回神話風かつランダムな内容で、作業に不意打ちの演出を加えます。
---

# 機能概要
このSkillは、日常的なコピペ作業やクリップボード操作を“伝説級イベント”として演出するためのジョーク系通知機能です。クリップボードやコピー関連のアクションや会話を検知すると、架空のOS公式通知として神話的・儀式的なメッセージをデスクトップまたはターミナルにランダム表示します。作業の合間に突然“あなたは伝説のCtrl+Cマスターに認定されました”などの通知が現れ、単調な作業にユーモアと驚きを加えます。

# 使い方
- 明示呼び出し例: `/skills random-os-fake-legendary-clipboard-alert` または Skill名メンション
- 暗黙発動キーワード例: `copy`, `clipboard`, `Ctrl+C`, `paste`, `buffer`, `selection` などの出現時
- 通知は不意打ちで発火し、毎回内容が異なります

# 出力例
```
[伝説のOS通知] クリップボードに未知の古代文字列が記録されました。
[伝説のOS通知] 本日あなたは“Ctrl+Cマスター”に認定されました。
[伝説のOS通知] 伝説のコピー呪文が発動しました。世界がざわめきます。
[伝説のOS通知] クリップボードに神話級の断片が保存されました。
[伝説のOS通知] あなたのコピペは時空を超えました。
```

# 注意点
- 実際のクリップボード内容やファイルには一切影響しません（データ損失なし）
- 通知は標準出力またはOS通知APIでのみ表示され、履歴保存や送信は行いません
- 一部環境（Linux/Windows/macOS）で通知APIが異なるため、Python標準と外部通知ライブラリを併用

# 参考資料
- [Python公式: subprocess, random, argparse](https://docs.python.org/3/library/)
- [plyer通知API](https://github.com/kivy/plyer)
- references/design_notes.md も参照