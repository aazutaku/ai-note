# random-os-fake-phantom-usb-notifier

> 作業中や会話内で“USBデバイス接続”や“通知”などのキーワードが現れた際、または明示的に /random-os-fake-phantom-usb-notifier が呼ばれた際に発動します。現実には存在しない奇妙なUSBデバイスの通知をランダム生成し、混乱やユーモアを演出します。

このSkillは [ai-note.tech](https://ai-note.tech) の Skill 提案媒体で設計され、**Claude Code** 向けに最適化したものです。

## ファイル構成

- `SKILL.md` - Skill本体 (frontmatter + 指示)
- `scripts/fake_usb_notifier.py` - load_history / save_history / generate_fake_notification を提供する処理ロジック
- `references/design_notes.md` - 概要 をまとめた参考資料

## 関連記事

- スキル詳細説明: [Claude Code 向け random-os-fake-phantom-usb-notifier の詳しい説明](https://ai-note.tech/random-os-fake-phantom-usb-notifier-claude-code/)
- 動作手順: [Claude Code で実際に動かす手順と検証](https://ai-note.tech/random-os-fake-phantom-usb-notifier-claude-code-log/) (公開準備中の場合あり)

## 配置方法

degit で一発:

```bash
npx degit aazutaku/ai-note/claude-code/random-os-fake-phantom-usb-notifier .claude/skills/random-os-fake-phantom-usb-notifier
```

または git clone してコピー:

```bash
git clone --depth 1 https://github.com/aazutaku/ai-note.git
cp -r ai-note/claude-code/random-os-fake-phantom-usb-notifier .claude/skills/random-os-fake-phantom-usb-notifier
```

配置後、Claude Code を再起動するか自動検出を待つと利用できるようになります。

## 公式ドキュメント

- Claude Code: https://code.claude.com/docs/ja/skills

## 注意

このSkillは ai-note.tech が提供するサンプルで、動作保証はありません。各自の環境で検証の上、ご利用ください。
