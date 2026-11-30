---
name: random-os-fake-quantum-enigma-alert
description: このSkillは、ターミナル操作や開発作業の合間に、意味不明な量子力学風ジョーク通知をランダムに発動します。明示的な /random-os-fake-quantum-enigma-alert 呼び出しや、"量子" "観測" "未確定" などのキーワードを含む会話・コマンド時にも自動発動します。
---

# 機能概要
このSkillは、開発現場やターミナル作業中に突如現れる“謎のOS公式・量子エニグマ警告”をランダムに生成・通知します。通知内容は「あなたの作業状態が同時に存在／未存在です」「観測者が増えるとバグも増えます」など、量子力学をモチーフにした完全に意味不明なジョークばかり。何の役にも立ちませんが、チームや個人開発の現場に哲学的混乱と笑いのカオスをもたらします。

# 使い方
- 明示呼び出し: `/random-os-fake-quantum-enigma-alert`
- 暗黙発動: "量子", "観測", "未確定", "シュレディンガー", "エニグマ" などのキーワードを含む会話やコマンド実行時に自動で発動します。
- 通知は標準出力（ターミナル）またはOSの通知機能（サポート環境のみ）で表示されます。

# 出力例
```
[OS Quantum Enigma Alert]
観測者が増えるとバグも増えます。

[OS Quantum Enigma Alert]
あなたの作業状態は同時に完了・未完了です。

[OS Quantum Enigma Alert]
このバグは観測するまで存在しません。

[OS Quantum Enigma Alert]
シュレディンガーのコミット：pushするまで成功か失敗かは未確定です。

[OS Quantum Enigma Alert]
同時に2つのバージョンが動作しています（たぶん）。
```

# 注意点
- 本Skillは実用的な警告や通知を一切行いません。
- 通知内容は完全にランダム生成され、毎回異なります。
- ローカルに通知履歴を保存しません。
- OS通知機能はLinux/macOS/Windowsの主要デスクトップ環境でのみサポートされます。

# 参考資料
- references/design_notes.md 参照
- Quantum joke inspiration: https://en.wikipedia.org/wiki/Quantum_mechanics
- OS通知API: https://docs.python.org/ja/3/library/subprocess.html, https://pypi.org/project/plyer/