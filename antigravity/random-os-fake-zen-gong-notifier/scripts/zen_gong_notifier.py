import sys
import os
import random
import time
import argparse
import platform
import subprocess
from threading import Thread

ZEN_MESSAGES = [
    "今こそ一息、無の境地へ。",
    "思考の波を静めよ。",
    "バグを手放しなさい。",
    "静寂は最高のデバッグ環境である。",
    "すべての変数を忘れよ。",
    "呼吸とともにリセットせよ。",
    "一行のコードに真理を見よ。",
    "今この瞬間に集中せよ。",
    "バグは幻、心の投影である。",
    "何もしない勇気を持て。"
]

NOTIFIER_TITLE = "OS Zen Gong Notifier"


def send_notification(title, message):
    system = platform.system()
    try:
        if system == "Darwin":  # macOS
            script = f'display notification "{message}" with title "{title}"'
            subprocess.run(["osascript", "-e", script], check=True)
        elif system == "Linux":
            subprocess.run(["notify-send", title, message], check=True)
        elif system == "Windows":
            try:
                from win10toast import ToastNotifier
                toaster = ToastNotifier()
                toaster.show_toast(title, message, duration=5)
            except ImportError:
                print(f"[{title}] {message}")
        else:
            print(f"[{title}] {message}")
    except Exception as e:
        print(f"[{title}] {message} (通知失敗: {e})")


def print_terminal_notification(title, message):
    border = "=" * (len(title) + 4)
    print(f"\n{border}\n  {title}\n{border}\n{message}\n")


def random_zen_message():
    return random.choice(ZEN_MESSAGES)


def zen_gong_event(use_terminal=False):
    message = random_zen_message()
    if use_terminal:
        print_terminal_notification(NOTIFIER_TITLE, message)
    else:
        send_notification(NOTIFIER_TITLE, message)


def background_zen_gong(interval_min=600, interval_max=1200, use_terminal=False, stop_after=None):
    start_time = time.time()
    count = 0
    while True:
        interval = random.randint(interval_min, interval_max)
        time.sleep(interval)
        zen_gong_event(use_terminal=use_terminal)
        count += 1
        if stop_after and count >= stop_after:
            break
        if stop_after and (time.time() - start_time) > stop_after * interval_max:
            break


def list_messages():
    print("-- OS Zen Gong メッセージ一覧 --")
    for i, msg in enumerate(ZEN_MESSAGES, 1):
        print(f"{i}. {msg}")


def summary():
    print("このスキルは、OS通知またはターミナル上でランダムな禅メッセージを表示します。")
    print(f"登録メッセージ数: {len(ZEN_MESSAGES)}")
    print(f"対応OS: macOS, Linux, Windows (一部制限あり)")


def main():
    parser = argparse.ArgumentParser(description="OS Zen Gong Notifier")
    subparsers = parser.add_subparsers(dest="command")

    parser_event = subparsers.add_parser("event", help="ランダムな禅通知を1回表示")
    parser_event.add_argument("--terminal", action="store_true", help="ターミナル上に表示")

    parser_bg = subparsers.add_parser("background", help="バックグラウンドで定期的に通知")
    parser_bg.add_argument("--min", type=int, default=600, help="最小間隔(秒)")
    parser_bg.add_argument("--max", type=int, default=1200, help="最大間隔(秒)")
    parser_bg.add_argument("--terminal", action="store_true", help="ターミナル上に表示")
    parser_bg.add_argument("--count", type=int, help="通知回数(省略時は無限)")

    parser_list = subparsers.add_parser("list", help="登録メッセージ一覧を表示")
    parser_summary = subparsers.add_parser("summary", help="Skill概要を表示")

    args = parser.parse_args()
    if args.command == "event":
        zen_gong_event(use_terminal=args.terminal)
    elif args.command == "background":
        try:
            background_zen_gong(
                interval_min=args.min,
                interval_max=args.max,
                use_terminal=args.terminal,
                stop_after=args.count
            )
        except KeyboardInterrupt:
            print("\n[終了] Zen Gong Notifier 停止")
    elif args.command == "list":
        list_messages()
    elif args.command == "summary":
        summary()
    else:
        parser.print_help()

if __name__ == '__main__':
    main()
