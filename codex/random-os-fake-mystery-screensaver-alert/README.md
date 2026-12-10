# random-os-fake-mystery-screensaver-alert

> 作業中やコマンド実行の合間、または /skills メニューや skill名の明示呼び出し時に発動。通知・警告・スクリーンセーバー・警戒・OS・ミステリー等のキーワードを含む文脈で自動発火します。

このSkillは [ai-note.tech](https://ai-note.tech) の Skill 提案媒体で設計され、**Codex** 向けに最適化したものです。

## ファイル構成

- `SKILL.md` - Skill本体 (frontmatter + 指示)
- `scripts/random_os_fake_mystery_screensaver_alert.py` - random-os-fake-mystery-screensaver-alert: 謎のOS警告をランダム表示するジョークツール
- `references/design_notes.md` - 概要 をまとめた参考資料

## 関連記事

- スキル詳細説明: [Codex 向け random-os-fake-mystery-screensaver-alert の詳しい説明](https://ai-note.tech/random-os-fake-mystery-screensaver-alert-codex/)
- 動作手順: [Codex で実際に動かす手順と検証](https://ai-note.tech/random-os-fake-mystery-screensaver-alert-codex-log/) (公開準備中の場合あり)

## 配置方法

degit で一発:

```bash
npx degit aazutaku/ai-note/codex/random-os-fake-mystery-screensaver-alert .agents/skills/random-os-fake-mystery-screensaver-alert
```

または git clone してコピー:

```bash
git clone --depth 1 https://github.com/aazutaku/ai-note.git
cp -r ai-note/codex/random-os-fake-mystery-screensaver-alert .agents/skills/random-os-fake-mystery-screensaver-alert
```

配置後、Codex を再起動するか自動検出を待つと利用できるようになります。

## 公式ドキュメント

- Codex: https://developers.openai.com/codex/skills

## 注意

このSkillは ai-note.tech が提供するサンプルで、動作保証はありません。各自の環境で検証の上、ご利用ください。
