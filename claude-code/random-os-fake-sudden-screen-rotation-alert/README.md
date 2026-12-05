# random-os-fake-sudden-screen-rotation-alert

> このSkillは、Claude Codeが作業中やコマンド実行の合間、または「画面」「OS」「警告」「回転」などのキーワードを含む文脈で、突然ランダムな“OS画面回転警告”を演出通知として表示したい場合に自動発動します。明示的な呼び出し（/random-os-fake-sudden-screen-rotation-alert）にも対応し、開発現場の雰囲気を和ませるジョーク用途に最適です。

このSkillは [ai-note.tech](https://ai-note.tech) の Skill 提案媒体で設計され、**Claude Code** 向けに最適化したものです。

## ファイル構成

- `SKILL.md` - Skill本体 (frontmatter + 指示)
- `scripts/random_os_fake_sudden_screen_rotation_alert.py` - Random OS Fake Sudden Screen Rotation Alert
- `references/design_notes.md` - 概要 をまとめた参考資料

## 関連記事

- スキル詳細説明: [Claude Code 向け random-os-fake-sudden-screen-rotation-alert の詳しい説明](https://ai-note.tech/random-os-fake-sudden-screen-rotation-alert-claude-code/)
- 動作手順: [Claude Code で実際に動かす手順と検証](https://ai-note.tech/random-os-fake-sudden-screen-rotation-alert-claude-code-log/) (公開準備中の場合あり)

## 配置方法

degit で一発:

```bash
npx degit aazutaku/ai-note/claude-code/random-os-fake-sudden-screen-rotation-alert .claude/skills/random-os-fake-sudden-screen-rotation-alert
```

または git clone してコピー:

```bash
git clone --depth 1 https://github.com/aazutaku/ai-note.git
cp -r ai-note/claude-code/random-os-fake-sudden-screen-rotation-alert .claude/skills/random-os-fake-sudden-screen-rotation-alert
```

配置後、Claude Code を再起動するか自動検出を待つと利用できるようになります。

## 公式ドキュメント

- Claude Code: https://code.claude.com/docs/ja/skills

## 注意

このSkillは ai-note.tech が提供するサンプルで、動作保証はありません。各自の環境で検証の上、ご利用ください。
