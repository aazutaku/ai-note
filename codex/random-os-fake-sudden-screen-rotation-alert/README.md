# random-os-fake-sudden-screen-rotation-alert

> コマンド実行中や作業の合間に、'画面回転警告'などのジョーク通知をランダムに表示し、開発現場の空気を和ませたい場合に発動。通知・演出・OS連携系のトリガーや、/skills menu、スキル名の明示呼び出しにも対応。

このSkillは [ai-note.tech](https://ai-note.tech) の Skill 提案媒体で設計され、**Codex** 向けに最適化したものです。

## ファイル構成

- `SKILL.md` - Skill本体 (frontmatter + 指示)
- `scripts/random_os_fake_sudden_screen_rotation_alert.py` - 謎のOS画面回転警告ジョーク通知スクリプト
- `references/design_notes.md` - 概要 をまとめた参考資料

## 関連記事

- スキル詳細説明: [Codex 向け random-os-fake-sudden-screen-rotation-alert の詳しい説明](https://ai-note.tech/random-os-fake-sudden-screen-rotation-alert-codex/)
- 動作手順: [Codex で実際に動かす手順と検証](https://ai-note.tech/random-os-fake-sudden-screen-rotation-alert-codex-log/) (公開準備中の場合あり)

## 配置方法

degit で一発:

```bash
npx degit aazutaku/ai-note/codex/random-os-fake-sudden-screen-rotation-alert .agents/skills/random-os-fake-sudden-screen-rotation-alert
```

または git clone してコピー:

```bash
git clone --depth 1 https://github.com/aazutaku/ai-note.git
cp -r ai-note/codex/random-os-fake-sudden-screen-rotation-alert .agents/skills/random-os-fake-sudden-screen-rotation-alert
```

配置後、Codex を再起動するか自動検出を待つと利用できるようになります。

## 公式ドキュメント

- Codex: https://developers.openai.com/codex/skills

## 注意

このSkillは ai-note.tech が提供するサンプルで、動作保証はありません。各自の環境で検証の上、ご利用ください。
