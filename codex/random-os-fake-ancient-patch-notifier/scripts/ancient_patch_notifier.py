import argparse
import random
import sys
import datetime
from typing import List

ANCIENT_PATCHES = [
    {
        "era": "紀元前200年",
        "patch": "ピラミッド建設用メモリ管理修正",
        "version": "v0.1.3-bc"
    },
    {
        "era": "14世紀暗黒時代",
        "patch": "錬金術的バッファオーバーフロー対策",
        "version": "v1.9.14-medieval"
    },
    {
        "era": "未来紀元9999年",
        "patch": "量子呪術セキュリティ更新",
        "version": "vQ-42"
    },
    {
        "era": "江戸時代",
        "patch": "浮世絵JPEG最適化",
        "version": "v2.0.0-edo"
    },
    {
        "era": "縄文時代",
        "patch": "土器キャッシュクリア",
        "version": "vJ-3000"
    },
    {
        "era": "中世ヨーロッパ",
        "patch": "騎士道プロトコル強化",
        "version": "vChivalry-1.2"
    },
    {
        "era": "古代ギリシャ",
        "patch": "パルテノン構造体最適化",
        "version": "vAthena-0.8"
    },
    {
        "era": "昭和初期",
        "patch": "タイプライターバッファ拡張",
        "version": "vShowa-19"
    },
    {
        "era": "呪術時代",
        "patch": "呪術的メモリリーク修正",
        "version": "v1.0.0-ancient"
    },
    {
        "era": "弥生時代",
        "patch": "水田データベース冗長化",
        "version": "vYayoi-2.1"
    },
    {
        "era": "西暦3000年",
        "patch": "AI感情エミュレーターパッチ",
        "version": "vAI-3K"
    },
    {
        "era": "古代ローマ",
        "patch": "コロッセオセキュリティゲート強化",
        "version": "vRome-1.0"
    },
    {
        "era": "平安時代",
        "patch": "和歌暗号化モジュール更新",
        "version": "vHeian-8.8"
    },
    {
        "era": "恐竜時代",
        "patch": "ティラノサウルス互換API追加",
        "version": "vDino-65M"
    }
]

PREFIXES = [
    "OSパッチ適用完了:",
    "パッチ適用通知:",
    "[PatchNotifier]", 
    "[Patch]", 
    "[通知]"
]

SUFFIXES = [
    "がシステムに導入されました。",
    "適用済み。",
    "を適用しました。",
    "が正常にインストールされました。"
]

LOG_HISTORY: List[str] = []


def generate_patch_message() -> str:
    patch = random.choice(ANCIENT_PATCHES)
    prefix = random.choice(PREFIXES)
    suffix = random.choice(SUFFIXES)
    if prefix.endswith(":"):
        msg = f"{prefix} {patch['era']}版「{patch['patch']}」({patch['version']}){suffix}"
    elif prefix.startswith("["):
        msg = f"{prefix} {patch['era']}『{patch['patch']}』({patch['version']}){suffix}"
    else:
        msg = f"{prefix} {patch['era']} {patch['patch']} {patch['version']} {suffix}"
    return msg


def log_patch_message(msg: str):
    timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    entry = f"[{timestamp}] {msg}"
    LOG_HISTORY.append(entry)
    print(entry)


def show_summary():
    print("--- Patch Notifier Summary ---")
    print(f"Total notifications: {len(LOG_HISTORY)}")
    if LOG_HISTORY:
        print("Last notification:")
        print(LOG_HISTORY[-1])
    else:
        print("No notifications yet.")


def list_history():
    if not LOG_HISTORY:
        print("No notifications logged in this session.")
        return
    print("--- Notification History (current session) ---")
    for entry in LOG_HISTORY:
        print(entry)


def main():
    parser = argparse.ArgumentParser(description="謎の古代パッチ適用通知をランダム生成・出力します。実害ゼロのジョークSkillです。")
    subparsers = parser.add_subparsers(dest="command", help="サブコマンド")

    parser_log = subparsers.add_parser("log", help="新しいパッチ通知を生成・表示")
    parser_log.add_argument("-n", "--num", type=int, default=1, help="通知回数 (デフォルト: 1)")

    parser_list = subparsers.add_parser("list", help="このセッションの通知履歴を表示")
    parser_summary = subparsers.add_parser("summary", help="通知サマリーを表示")

    args = parser.parse_args()

    if args.command == "log":
        for _ in range(args.num):
            msg = generate_patch_message()
            log_patch_message(msg)
    elif args.command == "list":
        list_history()
    elif args.command == "summary":
        show_summary()
    else:
        # デフォルトは1件出力
        msg = generate_patch_message()
        log_patch_message(msg)

if __name__ == '__main__':
    main()
