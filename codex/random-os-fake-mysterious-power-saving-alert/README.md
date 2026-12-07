# random-os-fake-mysterious-power-saving-alert

> コマンド実行中や作業が一定時間停滞した際、または/skillsメニューや skill名の明示呼び出し時に、意味不明な省エネ系OS警告をランダムに発動。通知・演出・OS連携のシナリオで活用。

このSkillは [ai-note.tech](https://ai-note.tech) の Skill 提案媒体で設計され、**Codex** 向けに最適化したものです。

## ファイル構成

- `SKILL.md` - Skill本体 (frontmatter + 指示)
- `scripts/mysterious_power_saving_alert.py` - 一定間隔ごとに警告を自動発動
- `references/design_notes.md` - 概要 をまとめた参考資料

## 関連記事

- スキル詳細説明: [Codex 向け random-os-fake-mysterious-power-saving-alert の詳しい説明](https://ai-note.tech/random-os-fake-mysterious-power-saving-alert-codex/)
- 動作手順: [Codex で実際に動かす手順と検証](https://ai-note.tech/random-os-fake-mysterious-power-saving-alert-codex-log/) (公開準備中の場合あり)

## 配置方法

degit で一発:

```bash
npx degit aazutaku/ai-note/codex/random-os-fake-mysterious-power-saving-alert .agents/skills/random-os-fake-mysterious-power-saving-alert
```

または git clone してコピー:

```bash
git clone --depth 1 https://github.com/aazutaku/ai-note.git
cp -r ai-note/codex/random-os-fake-mysterious-power-saving-alert .agents/skills/random-os-fake-mysterious-power-saving-alert
```

配置後、Codex を再起動するか自動検出を待つと利用できるようになります。

## 公式ドキュメント

- Codex: https://developers.openai.com/codex/skills

## 注意

このSkillは ai-note.tech が提供するサンプルで、動作保証はありません。各自の環境で検証の上、ご利用ください。
