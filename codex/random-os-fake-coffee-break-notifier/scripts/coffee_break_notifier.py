import sys
import os
import random
import time
import argparse
import platform
import subprocess
from datetime import datetime, timedelta

NOTIFICATIONS = [
    "[OS通知] 推奨: 今すぐコーヒー豆の在庫を確認してください。",
    "[OS警告] カフェイン不足による生産性低下を検出しました。",
    "[OS推奨] 5分間のコーヒーブレイクをお楽しみください。",
    "[OS通知] コーヒーフィルター残量にご注意ください。",
    "[OS警告] 謎のエラー: コーヒーブレイク未実施。",
    "[OS推奨] 紅茶派の方も安心してご利用ください。",
    "[OS通知] 作業効率化のため、今すぐ休憩を推奨します。",
    "[OS通知] OS公式: 至福の珈琲抽出タイムです。",
    "[OS警告] コーヒーサーバーが見当たりません。",
    "[OS推奨] そろそろカフェインチャージを。",
    "[OS通知] 休憩推奨: 画面から目を離してコーヒーを。",
    "[OS警告] コーヒーブレイク未検出。生産性に影響の恐れ。",
    "[OS通知] コーヒー派も紅茶派もお茶派も歓迎します。",
    "[OS推奨] 次回の休憩はコーヒーと共に。",
    "[OS通知] 作業集中度が高すぎます。コーヒータイム推奨。"
]

TRIGGER_KEYWORDS = [
    "コーヒー", "休憩", "集中", "眠気", "カフェイン", "coffee", "break", "rest", "focus"
]

SESSION_FILE = os.path.expanduser("~/.coffee_break_notifier_session")


def send_desktop_notification(message):
    system = platform.system()
    try:
        if system == "Darwin":  # macOS
            subprocess.run([
                "osascript", "-e",
                f'display notification "{message}" with title "OS公式コーヒーブレイク通知"'
            ], check=True)
        elif system == "Linux":
            subprocess.run([
                "notify-send", "OS公式コーヒーブレイク通知", message
            ], check=True)
        elif system == "Windows":
            import ctypes
            from ctypes import wintypes
            import threading
            def toast():
                try:
                    from win10toast import ToastNotifier
                    toaster = ToastNotifier()
                    toaster.show_toast("OS公式コーヒーブレイク通知", message, duration=5)
                except ImportError:
                    print(message)
            threading.Thread(target=toast).start()
        else:
            print(message)
    except Exception as e:
        print(f"[通知失敗] {message}")


def print_terminal_notification(message):
    print(message)


def pick_random_notification():
    return random.choice(NOTIFICATIONS)


def should_trigger_implicit(text):
    for kw in TRIGGER_KEYWORDS:
        if kw.lower() in text.lower():
            return True
    return False


def save_session_time():
    with open(SESSION_FILE, 'w') as f:
        f.write(str(datetime.now().timestamp()))


def load_session_time():
    if not os.path.exists(SESSION_FILE):
        return None
    try:
        with open(SESSION_FILE, 'r') as f:
            ts = float(f.read().strip())
            return datetime.fromtimestamp(ts)
    except Exception:
        return None


def notify(args):
    message = pick_random_notification()
    if args.desktop:
        send_desktop_notification(message)
    else:
        print_terminal_notification(message)
    save_session_time()


def monitor(args):
    print("[Monitor] コーヒーブレイク通知を監視中。Ctrl+Cで停止。")
    interval = args.interval
    last_notified = load_session_time() or datetime.now()
    try:
        while True:
            now = datetime.now()
            if (now - last_notified) > timedelta(minutes=interval):
                message = pick_random_notification()
                if args.desktop:
                    send_desktop_notification(message)
                else:
                    print_terminal_notification(message)
                last_notified = now
                save_session_time()
            time.sleep(30)
    except KeyboardInterrupt:
        print("\n[Monitor] 停止しました。")


def check_keywords(args):
    if not args.text:
        print("[Error] --text 引数が必要です。例: --text 'コーヒー休憩したい'")
        sys.exit(1)
    if should_trigger_implicit(args.text):
        message = pick_random_notification()
        if args.desktop:
            send_desktop_notification(message)
        else:
            print_terminal_notification(message)
        save_session_time()
    else:
        print("[Info] キーワード未検出。通知は発動しません。")


def list_messages(args):
    for msg in NOTIFICATIONS:
        print(msg)


def main():
    parser = argparse.ArgumentParser(description="謎のOS公式・コーヒーブレイク推奨通知スキル")
    subparsers = parser.add_subparsers(dest="command")

    notify_parser = subparsers.add_parser("notify", help="今すぐランダム通知を表示")
    notify_parser.add_argument("--desktop", action="store_true", help="デスクトップ通知を使う")
    notify_parser.set_defaults(func=notify)

    monitor_parser = subparsers.add_parser("monitor", help="定期的に通知を発動")
    monitor_parser.add_argument("--interval", type=int, default=60, help="通知間隔(分)")
    monitor_parser.add_argument("--desktop", action="store_true", help="デスクトップ通知を使う")
    monitor_parser.set_defaults(func=monitor)

    keyword_parser = subparsers.add_parser("check", help="テキスト中のキーワードで通知")
    keyword_parser.add_argument("--text", type=str, help="チェックするテキスト")
    keyword_parser.add_argument("--desktop", action="store_true", help="デスクトップ通知を使う")
    keyword_parser.set_defaults(func=check_keywords)

    list_parser = subparsers.add_parser("list", help="通知メッセージ一覧を表示")
    list_parser.set_defaults(func=list_messages)

    args = parser.parse_args()
    if not args.command:
        parser.print_help()
        sys.exit(0)
    args.func(args)

if __name__ == '__main__':
    main()
