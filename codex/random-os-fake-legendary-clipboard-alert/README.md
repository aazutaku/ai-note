# random-os-fake-legendary-clipboard-alert

> このSkillは、コピーやクリップボード関連の操作・会話・コマンド（例: copy, clipboard, Ctrl+C, paste, buffer, selection）が出現した際、または明示的に呼び出された場合に発動します。通知は毎回神話風かつランダムな内容で、作業に不意打ちの演出を加えます。

このSkillは [ai-note.tech](https://ai-note.tech) の Skill 提案媒体で設計され、**Codex** 向けに最適化したものです。

## ファイル構成

- `SKILL.md` - Skill本体 (frontmatter + 指示)
- `scripts/legendary_clipboard_alert.py` - 伝説のクリップボード通知Skill
- `references/design_notes.md` - 概要 をまとめた参考資料

## 関連記事

- スキル詳細説明: [Codex 向け random-os-fake-legendary-clipboard-alert の詳しい説明](https://ai-note.tech/random-os-fake-legendary-clipboard-alert-codex/)
- 動作手順: [Codex で実際に動かす手順と検証](https://ai-note.tech/random-os-fake-legendary-clipboard-alert-codex-log/) (公開準備中の場合あり)

## 配置方法

degit で一発:

```bash
npx degit aazutaku/ai-note/codex/random-os-fake-legendary-clipboard-alert .agents/skills/random-os-fake-legendary-clipboard-alert
```

または git clone してコピー:

```bash
git clone --depth 1 https://github.com/aazutaku/ai-note.git
cp -r ai-note/codex/random-os-fake-legendary-clipboard-alert .agents/skills/random-os-fake-legendary-clipboard-alert
```

配置後、Codex を再起動するか自動検出を待つと利用できるようになります。

## 公式ドキュメント

- Codex: https://developers.openai.com/codex/skills

## 注意

このSkillは ai-note.tech が提供するサンプルで、動作保証はありません。各自の環境で検証の上、ご利用ください。
