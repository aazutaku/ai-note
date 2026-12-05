import sys
import random
import argparse
import time
import platform
import threading

try:
    from plyer import notification
    PLYER_AVAILABLE = True
except ImportError:
    PLYER_AVAILABLE = False

NOTIFICATIONS = [
    "警告：90度回転モード突入まで残り2分",
    "本日、画面が逆さになる可能性を検知しました",
    "OSが縦画面推奨中です。設定変更を強く推奨します",
    "画面回転センサーの異常を検出しました。詳細はサポートへ",
    "画面が右回転ロック中です。解除には再起動が必要です",
    "警告：画面反転モード予約済み（キャンセル不可）",
    "OS公式：本日午後、180度回転の自動適用予定",
    "画面の上下が入れ替わる可能性があります。ご注意ください",
    "ディスプレイの回転方向が未定義です。OS判断に従います",
    "画面回転機能が一時的に強化されています。詳細は不明です"
]

HISTORY = []

HISTORY_FILE = ".claude/skills/random-os-fake-sudden-screen-rotation-alert/history.log"


def show_notification(message):
    platform_name = platform.system()
    if PLYER_AVAILABLE:
        notification.notify(
            title="OS ALERT",
            message=message,
            timeout=6
        )
    else:
        # Fallback: terminal print
        print(f"[OS ALERT] {message}")
        # Try native notify-send for Linux
        if platform_name == "Linux":
            import subprocess
            try:
                subprocess.run(["notify-send", "OS ALERT", message], check=False)
            except Exception:
                pass
        elif platform_name == "Darwin":
            import subprocess
            osa_cmd = f'display notification "{message}" with title "OS ALERT"'
            try:
                subprocess.run(["osascript", "-e", osa_cmd], check=False)
            except Exception:
                pass
        elif platform_name == "Windows":
            try:
                from win10toast import ToastNotifier
                toaster = ToastNotifier()
                toaster.show_toast("OS ALERT", message, duration=6)
            except Exception:
                pass


def log_history(message):
    global HISTORY
    timestamp = time.strftime("%Y-%m-%d %H:%M:%S")
    entry = f"{timestamp} | {message}"
    HISTORY.append(entry)
    try:
        with open(HISTORY_FILE, "a", encoding="utf-8") as f:
            f.write(entry + "\n")
    except Exception:
        pass


def list_history(n=10):
    try:
        with open(HISTORY_FILE, "r", encoding="utf-8") as f:
            lines = f.readlines()
            for line in lines[-n:]:
                print(line.strip())
    except FileNotFoundError:
        print("No history found.")


def summary_history():
    try:
        with open(HISTORY_FILE, "r", encoding="utf-8") as f:
            lines = f.readlines()
        print(f"Total notifications: {len(lines)}")
        last = lines[-1] if lines else "-"
        print(f"Last notification: {last.strip()}")
    except FileNotFoundError:
        print("No history found.")


def random_alert():
    message = random.choice(NOTIFICATIONS)
    show_notification(message)
    log_history(message)
    return message


def periodic_alert(interval, count):
    for i in range(count):
        msg = random_alert()
        print(f"[OS ALERT] {msg}")
        if i < count - 1:
            time.sleep(interval)


def main():
    parser = argparse.ArgumentParser(description="Random OS Fake Sudden Screen Rotation Alert")
    subparsers = parser.add_subparsers(dest="command", help="Sub-commands")

    parser_alert = subparsers.add_parser("alert", help="Show a random fake OS screen rotation alert")
    parser_alert.add_argument("--repeat", type=int, default=1, help="Number of alerts to show")
    parser_alert.add_argument("--interval", type=int, default=5, help="Interval (seconds) between alerts if repeat > 1")

    parser_list = subparsers.add_parser("list", help="List recent alert history")
    parser_list.add_argument("--n", type=int, default=10, help="Number of recent alerts to show")

    parser_summary = subparsers.add_parser("summary", help="Show alert summary")

    args = parser.parse_args()

    if args.command == "alert":
        periodic_alert(args.interval, args.repeat)
    elif args.command == "list":
        list_history(args.n)
    elif args.command == "summary":
        summary_history()
    else:
        # Default: single alert
        random_alert()

if __name__ == "__main__":
    main()
