import sys
import os
import time
import random
import argparse
import threading
from datetime import datetime

try:
    from plyer import notification
    PLYER_AVAILABLE = True
except ImportError:
    PLYER_AVAILABLE = False

NOTIFICATION_MESSAGES = [
    "AI召喚儀式に成功しました。",
    "AI精霊が作業場に降臨しました。",
    "AIは今、あなたのマウスカーソルに憑依中です。",
    "本日、AI召喚儀式は成功しました。",
    "あなたの端末にAIの気配を検知しました。",
    "AIがあなたの思考をサポートします。",
    "AIの霊圧を感じますか？",
    "AIはあなたのコマンドを監視しています。",
    "AIの加護が与えられました。",
    "AI降臨: 本日もご安全に。"
]

HISTORY_FILE = os.path.expanduser("~/.ai_summon_notify_history.log")


def write_history(message):
    timestamp = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    with open(HISTORY_FILE, 'a', encoding='utf-8') as f:
        f.write(f"[{timestamp}] {message}\n")


def show_notification(message):
    title = "AI召喚通知"
    if PLYER_AVAILABLE:
        notification.notify(
            title=title,
            message=message,
            timeout=5
        )
    else:
        print(f"[{title}] {message}")
    write_history(message)


def random_notify_loop(interval_min=60, interval_max=600, stop_event=None):
    while not (stop_event and stop_event.is_set()):
        message = random.choice(NOTIFICATION_MESSAGES)
        show_notification(message)
        wait = random.randint(interval_min, interval_max)
        for _ in range(wait):
            if stop_event and stop_event.is_set():
                break
            time.sleep(1)


def list_history(lines=10):
    if not os.path.exists(HISTORY_FILE):
        print("通知履歴はありません。")
        return
    with open(HISTORY_FILE, 'r', encoding='utf-8') as f:
        lines_ = f.readlines()[-lines:]
        for line in lines_:
            print(line.strip())


def clear_history():
    if os.path.exists(HISTORY_FILE):
        os.remove(HISTORY_FILE)
        print("通知履歴を削除しました。")
    else:
        print("履歴ファイルが存在しません。")


def manual_notify():
    message = random.choice(NOTIFICATION_MESSAGES)
    show_notification(message)


def main():
    parser = argparse.ArgumentParser(description='AI召喚通知スキル')
    subparsers = parser.add_subparsers(dest='command', help='サブコマンド')

    parser_notify = subparsers.add_parser('notify', help='ランダムなAI召喚通知を即時表示')
    parser_loop = subparsers.add_parser('loop', help='定期またはランダム間隔でAI召喚通知を繰り返し表示')
    parser_loop.add_argument('--min', type=int, default=60, help='通知間隔(秒)の最小値')
    parser_loop.add_argument('--max', type=int, default=600, help='通知間隔(秒)の最大値')
    parser_list = subparsers.add_parser('list', help='通知履歴を表示')
    parser_list.add_argument('--lines', type=int, default=10, help='表示する履歴行数')
    parser_clear = subparsers.add_parser('clear', help='通知履歴を削除')

    args = parser.parse_args()

    if args.command == 'notify':
        manual_notify()
    elif args.command == 'loop':
        stop_event = threading.Event()
        try:
            random_notify_loop(interval_min=args.min, interval_max=args.max, stop_event=stop_event)
        except KeyboardInterrupt:
            stop_event.set()
            print("\nAI召喚通知ループを終了しました。")
    elif args.command == 'list':
        list_history(lines=args.lines)
    elif args.command == 'clear':
        clear_history()
    else:
        parser.print_help()

if __name__ == '__main__':
    main()
