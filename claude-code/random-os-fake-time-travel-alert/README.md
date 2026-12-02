# random-os-fake-time-travel-alert

> このSkillは、コマンド実行や作業の合間に“タイムトラベル警告”などのジョーク通知をランダム表示します。警告・未来干渉・時代変換など、時空ネタの演出が必要な場面や、作業の雰囲気を和らげたい時に発動してください。

このSkillは [ai-note.tech](https://ai-note.tech) の Skill 提案媒体で設計され、**Claude Code** 向けに最適化したものです。

## ファイル構成

- `SKILL.md` - Skill本体 (frontmatter + 指示)
- `scripts/time_travel_alert.py` - ランダムなタイムトラベル警告を表示するジョークSkill
- `references/design_notes.md` - 概要 をまとめた参考資料

## 関連記事

- スキル詳細説明: [Claude Code 向け random-os-fake-time-travel-alert の詳しい説明](https://ai-note.tech/random-os-fake-time-travel-alert-claude-code/)
- 動作手順: [Claude Code で実際に動かす手順と検証](https://ai-note.tech/random-os-fake-time-travel-alert-claude-code-log/) (公開準備中の場合あり)

## 配置方法

degit で一発:

```bash
npx degit aazutaku/ai-note/claude-code/random-os-fake-time-travel-alert .claude/skills/random-os-fake-time-travel-alert
```

または git clone してコピー:

```bash
git clone --depth 1 https://github.com/aazutaku/ai-note.git
cp -r ai-note/claude-code/random-os-fake-time-travel-alert .claude/skills/random-os-fake-time-travel-alert
```

配置後、Claude Code を再起動するか自動検出を待つと利用できるようになります。

## 公式ドキュメント

- Claude Code: https://code.claude.com/docs/ja/skills

## 注意

このSkillは ai-note.tech が提供するサンプルで、動作保証はありません。各自の環境で検証の上、ご利用ください。
