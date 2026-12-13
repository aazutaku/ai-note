---
name: random-os-fake-mysterious-system-sound-notifier
description: ターミナル操作やコマンド実行時など、作業中に突如“謎のOS公式・ミステリアス効果音通知”をランダムで発動します。triggerType: always/semantic-or-explicit, キーワード: notify, sound, mysterious, random, system, effect, os, fun。
---

# 機能概要
このSkillは、日々のターミナル作業やスクリプト実行時に、突然“謎のOS公式・ミステリアス効果音通知”をデスクトップやターミナルにランダムで発生させます。効果音は「システムが何かを成し遂げた気にさせる音」や「昭和家電風の起動音」、「正体不明なファンファーレ」など、意味不明かつユーモラスなものばかり。通知テキストも毎回変化し、「今、あなたの作業に祝福の鐘が鳴る」「OSの機嫌が良くなった気がする」など、現実が一瞬バグるような体験を提供します。作業の合間に遊び心やちょっとしたスパイスを加えたい時に最適です。

# 使い方
- 明示呼び出し例: `/random-os-fake-mysterious-system-sound-notifier`
- 暗黙発動キーワード例: notify, sound, mysterious, random, system, effect, os, fun などを含むコマンドや会話文で自動発動します。
- CLIサブコマンド: `play`（即時発動）、`list`（利用可能な効果音一覧）、`summary`（最近の発動履歴要約）

# 出力例
```
[通知] 今、あなたの作業に祝福の鐘が鳴る
[サウンド] mysterious_fanfare_003.wav を再生中...
[通知] OSの機嫌が良くなった気がする
[サウンド] retro_appliance_boot_01.wav を再生中...
[通知] システムが何かを成し遂げた気がする
[サウンド] unknown_achievement_002.wav を再生中...
```

# 注意点
- 効果音ファイルはスキル内に同梱またはインターネット経由で取得します
- 音量や通知方法はOSの設定に依存します。ヘッドフォン推奨
- ローカル環境でのみ動作。サーバーやリモート環境では通知が届かない場合があります
- 除外パス: システム管理領域や重要なバッチ処理では自動発動しません

# 参考資料
- 参考: [playsound公式](https://github.com/TaylorSMarks/playsound), [notify2公式](https://github.com/caronc/apprise)
- 詳細は references/design_notes.md 参照