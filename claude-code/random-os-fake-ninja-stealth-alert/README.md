# random-os-fake-ninja-stealth-alert

> 作業中やコマンド実行の合間に、"忍者"をテーマにした謎のOS公式風ステルス警告をランダムで表示します。集中力が切れた時や、コミット・PR・ビルド・テスト等のキーワードを含む操作時に自動発動。明示的に /random-os-fake-ninja-stealth-alert で手動発動も可能。実害ゼロ、笑いと忍者感MAXの演出用Skillです。

このSkillは [ai-note.tech](https://ai-note.tech) の Skill 提案媒体で設計され、**Claude Code** 向けに最適化したものです。

## ファイル構成

- `SKILL.md` - Skill本体 (frontmatter + 指示)
- `scripts/ninja_stealth_alert.py` - OS Ninja Stealth Alert - 忍者警告ジョーク通知ツール
- `references/design_notes.md` - 概要 をまとめた参考資料

## 関連記事

- スキル詳細説明: [Claude Code 向け random-os-fake-ninja-stealth-alert の詳しい説明](https://ai-note.tech/random-os-fake-ninja-stealth-alert-claude-code/)
- 動作手順: [Claude Code で実際に動かす手順と検証](https://ai-note.tech/random-os-fake-ninja-stealth-alert-claude-code-log/) (公開準備中の場合あり)

## 配置方法

degit で一発:

```bash
npx degit aazutaku/ai-note/claude-code/random-os-fake-ninja-stealth-alert .claude/skills/random-os-fake-ninja-stealth-alert
```

または git clone してコピー:

```bash
git clone --depth 1 https://github.com/aazutaku/ai-note.git
cp -r ai-note/claude-code/random-os-fake-ninja-stealth-alert .claude/skills/random-os-fake-ninja-stealth-alert
```

配置後、Claude Code を再起動するか自動検出を待つと利用できるようになります。

## 公式ドキュメント

- Claude Code: https://code.claude.com/docs/ja/skills

## 注意

このSkillは ai-note.tech が提供するサンプルで、動作保証はありません。各自の環境で検証の上、ご利用ください。
