# random-os-fake-mysterious-progress-bar

> このSkillは、Claude Codeが長時間の処理や待機、またはユーザーが進捗を気にしそうなコマンド（build, compile, download, install, sync など）を実行した際、または明示的に /random-os-fake-mysterious-progress-bar を呼び出した際に発動します。進捗バーの内容・進捗率は毎回ランダムで、100%になっても何も起きません。

このSkillは [ai-note.tech](https://ai-note.tech) の Skill 提案媒体で設計され、**Claude Code** 向けに最適化したものです。

## ファイル構成

- `SKILL.md` - Skill本体 (frontmatter + 指示)
- `scripts/mysterious_progress_bar.py` - 謎のOS公式・進捗バーを表示します
- `references/design_notes.md` - 概要 をまとめた参考資料

## 関連記事

- スキル詳細説明: [Claude Code 向け random-os-fake-mysterious-progress-bar の詳しい説明](https://ai-note.tech/random-os-fake-mysterious-progress-bar-claude-code/)
- 動作手順: [Claude Code で実際に動かす手順と検証](https://ai-note.tech/random-os-fake-mysterious-progress-bar-claude-code-log/) (公開準備中の場合あり)

## 配置方法

degit で一発:

```bash
npx degit aazutaku/ai-note/claude-code/random-os-fake-mysterious-progress-bar .claude/skills/random-os-fake-mysterious-progress-bar
```

または git clone してコピー:

```bash
git clone --depth 1 https://github.com/aazutaku/ai-note.git
cp -r ai-note/claude-code/random-os-fake-mysterious-progress-bar .claude/skills/random-os-fake-mysterious-progress-bar
```

配置後、Claude Code を再起動するか自動検出を待つと利用できるようになります。

## 公式ドキュメント

- Claude Code: https://code.claude.com/docs/ja/skills

## 注意

このSkillは ai-note.tech が提供するサンプルで、動作保証はありません。各自の環境で検証の上、ご利用ください。
