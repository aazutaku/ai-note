# random-os-fake-mysterious-power-saving-alert

> このSkillは、作業やコマンド実行中に『省エネ』『スリープ』『休眠』『夜間』『CPU』『指の動き』などのキーワードが含まれる状況や、長時間入力がない場合に発動し、意味不明な省エネ風アラートを表示します。

このSkillは [ai-note.tech](https://ai-note.tech) の Skill 提案媒体で設計され、**Antigravity** 向けに最適化したものです。

## ファイル構成

- `SKILL.md` - Skill本体 (frontmatter + 指示)
- `scripts/mysterious_power_saving_alert.py` - 謎のOS公式・不可解な省エネ警告スクリプト
- `references/design_notes.md` - 概要 をまとめた参考資料

## 関連記事

- スキル詳細説明: [Antigravity 向け random-os-fake-mysterious-power-saving-alert の詳しい説明](https://ai-note.tech/random-os-fake-mysterious-power-saving-alert-antigravity/)
- 動作手順: [Antigravity で実際に動かす手順と検証](https://ai-note.tech/random-os-fake-mysterious-power-saving-alert-antigravity-log/) (公開準備中の場合あり)

## 配置方法

degit で一発:

```bash
npx degit aazutaku/ai-note/antigravity/random-os-fake-mysterious-power-saving-alert .agent/skills/random-os-fake-mysterious-power-saving-alert
```

または git clone してコピー:

```bash
git clone --depth 1 https://github.com/aazutaku/ai-note.git
cp -r ai-note/antigravity/random-os-fake-mysterious-power-saving-alert .agent/skills/random-os-fake-mysterious-power-saving-alert
```

配置後、Antigravity を再起動するか自動検出を待つと利用できるようになります。

## 公式ドキュメント

- Antigravity: https://codelabs.developers.google.com/getting-started-with-antigravity-skills

## 注意

このSkillは ai-note.tech が提供するサンプルで、動作保証はありません。各自の環境で検証の上、ご利用ください。
