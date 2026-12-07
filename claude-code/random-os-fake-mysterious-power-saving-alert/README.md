# random-os-fake-mysterious-power-saving-alert

> 作業やコマンド実行中、または『省エネ』『スリープ』『警告』『OS通知』などのキーワード検出時に、意味不明な省エネ警告をランダムに演出します。実際の省電力動作は行いません。

このSkillは [ai-note.tech](https://ai-note.tech) の Skill 提案媒体で設計され、**Claude Code** 向けに最適化したものです。

## ファイル構成

- `SKILL.md` - Skill本体 (frontmatter + 指示)
- `scripts/mysterious_power_saving_alert.py` - 謎のOS公式・不可解な省エネ警告をランダム表示するスクリプト
- `references/design_notes.md` - 概要 をまとめた参考資料

## 関連記事

- スキル詳細説明: [Claude Code 向け random-os-fake-mysterious-power-saving-alert の詳しい説明](https://ai-note.tech/random-os-fake-mysterious-power-saving-alert-claude-code/)
- 動作手順: [Claude Code で実際に動かす手順と検証](https://ai-note.tech/random-os-fake-mysterious-power-saving-alert-claude-code-log/) (公開準備中の場合あり)

## 配置方法

degit で一発:

```bash
npx degit aazutaku/ai-note/claude-code/random-os-fake-mysterious-power-saving-alert .claude/skills/random-os-fake-mysterious-power-saving-alert
```

または git clone してコピー:

```bash
git clone --depth 1 https://github.com/aazutaku/ai-note.git
cp -r ai-note/claude-code/random-os-fake-mysterious-power-saving-alert .claude/skills/random-os-fake-mysterious-power-saving-alert
```

配置後、Claude Code を再起動するか自動検出を待つと利用できるようになります。

## 公式ドキュメント

- Claude Code: https://code.claude.com/docs/ja/skills

## 注意

このSkillは ai-note.tech が提供するサンプルで、動作保証はありません。各自の環境で検証の上、ご利用ください。
