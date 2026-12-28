import random
import sys
import os
import datetime
from pathlib import Path

try:
    from plyer import notification
    PLYER_AVAILABLE = True
except ImportError:
    PLYER_AVAILABLE = False

HAIKU_FIRST = [
    "桜散る", "春眠中", "青空に", "闇深く", "風そよぐ", "月光下", "霧の中", "雨音に", "朝焼けや", "星消えて"
]
HAIKU_SECOND = [
    "ファイル消えたり", "タスク落ちたり", "メモリ流れて", "プロセス止まり", "権限奪われ", "接続切れて", "バグが踊り", "カーネル叫び", "ログが滲み", "エラー溢れて"
]
HAIKU_THIRD = [
    "存在せず", "起き上がれず", "帰らない", "再起不能", "応答なし", "夢の中", "見つからず", "忘れられて", "修復不能", "静かに消ゆ"
]

LOG_PATH = Path(__file__).parent / "haiku_log.txt"


def generate_haiku():
    first = random.choice(HAIKU_FIRST)
    second = random.choice(HAIKU_SECOND)
    third = random.choice(HAIKU_THIRD)
    return f"{first}    {second}    {third}"


def notify_haiku(haiku):
    title = "OS Error Haiku"
    if PLYER_AVAILABLE:
        try:
            notification.notify(
                title=title,
                message=haiku,
                app_name="FakeOS",
                timeout=6
            )
        except Exception as e:
            print(f"[通知失敗] {e}")
            print(f"[OS Error Haiku]\n{haiku}")
    else:
        # Linuxならnotify-send利用
        if sys.platform.startswith("linux"):
            try:
                os.system(f'notify-send "{title}" "{haiku}"')
            except Exception as e:
                print(f"[通知失敗] {e}")
                print(f"[OS Error Haiku]\n{haiku}")
        else:
            print(f"[OS Error Haiku]\n{haiku}")


def log_haiku(haiku):
    timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    with open(LOG_PATH, "a", encoding="utf-8") as f:
        f.write(f"[{timestamp}] {haiku}\n")


def list_haiku():
    if not LOG_PATH.exists():
        print("まだハイクは生成されていません。")
        return
    with open(LOG_PATH, "r", encoding="utf-8") as f:
        lines = f.readlines()
        if not lines:
            print("まだハイクは生成されていません。")
            return
        print("=== 過去のエラーハイク一覧 ===")
        for line in lines[-20:]:
            print(line.strip())


def main():
    import argparse
    parser = argparse.ArgumentParser(description="ランダムOS偽エラーハイク通知スクリプト")
    subparsers = parser.add_subparsers(dest="command", help="サブコマンド")

    parser_notify = subparsers.add_parser("notify", help="ランダムハイクを生成し通知")
    parser_list = subparsers.add_parser("list", help="過去のハイク一覧を表示")
    parser_generate = subparsers.add_parser("generate", help="ハイクのみ生成・表示")
    parser_summary = subparsers.add_parser("summary", help="ハイク生成数サマリ表示")

    args = parser.parse_args()

    if args.command == "notify":
        haiku = generate_haiku()
        notify_haiku(haiku)
        log_haiku(haiku)
        print(f"[OS Error Haiku]\n{haiku}")
    elif args.command == "list":
        list_haiku()
    elif args.command == "generate":
        haiku = generate_haiku()
        print(f"[OS Error Haiku]\n{haiku}")
    elif args.command == "summary":
        if LOG_PATH.exists():
            with open(LOG_PATH, "r", encoding="utf-8") as f:
                count = sum(1 for _ in f)
            print(f"これまでに生成されたエラーハイク数: {count}")
        else:
            print("まだハイクは生成されていません。")
    else:
        parser.print_help()

if __name__ == '__main__':
    main()
