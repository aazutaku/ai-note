# random-os-fake-ancient-poet-alert

> Claude Codeがコマンド実行後や作業の合間、または/skill-name明示呼び出し時に、毎回異なる古代詩人や謎のOS公式からの警句・詩文をランダム通知するSkill。通知・演出・OS連携カテゴリで、シュールな文学的カオスを作業現場にもたらします。

このSkillは [ai-note.tech](https://ai-note.tech) の Skill 提案媒体で設計され、**Claude Code** 向けに最適化したものです。

## ファイル構成

- `SKILL.md` - Skill本体 (frontmatter + 指示)
- `scripts/random_os_fake_ancient_poet_alert.py` - 謎のOS公式・古代詩人警句通知スクリプト
- `references/design_notes.md` - 概要 をまとめた参考資料

## 関連記事

- スキル詳細説明: [Claude Code 向け random-os-fake-ancient-poet-alert の詳しい説明](https://ai-note.tech/random-os-fake-ancient-poet-alert-claude-code/)
- 動作手順: [Claude Code で実際に動かす手順と検証](https://ai-note.tech/random-os-fake-ancient-poet-alert-claude-code-log/) (公開準備中の場合あり)

## 配置方法

degit で一発:

```bash
npx degit aazutaku/ai-note/claude-code/random-os-fake-ancient-poet-alert .claude/skills/random-os-fake-ancient-poet-alert
```

または git clone してコピー:

```bash
git clone --depth 1 https://github.com/aazutaku/ai-note.git
cp -r ai-note/claude-code/random-os-fake-ancient-poet-alert .claude/skills/random-os-fake-ancient-poet-alert
```

配置後、Claude Code を再起動するか自動検出を待つと利用できるようになります。

## 公式ドキュメント

- Claude Code: https://code.claude.com/docs/ja/skills

## 注意

このSkillは ai-note.tech が提供するサンプルで、動作保証はありません。各自の環境で検証の上、ご利用ください。
