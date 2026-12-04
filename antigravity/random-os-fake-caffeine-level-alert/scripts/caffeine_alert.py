import sys
import random
import time
import argparse
import platform
import subprocess
from datetime import datetime
try:
    from plyer import notification
    PLYER_AVAILABLE = True
except ImportError:
    PLYER_AVAILABLE = False

ALERT_MESSAGES = [
    {
        "title": "警告: あなたの血中カフェイン濃度は残り {level:.1f}mg/L です",
        "body": "推定：今の集中力はコーヒー{cups}杯分\n再充填推奨まで {minutes}分"
    },
    {
        "title": "注意: カフェイン残量が枯渇寸前です",
        "body": "現在値: {level:.1f}mg/L (推定)\n集中力: {focus}"
    },
    {
        "title": "情報: コーヒーブレイク推奨タイミングです",
        "body": "推定カフェイン: {level:.1f}mg/L\n次の休憩まで {minutes}分"
    },
    {
        "title": "警告: 集中力が低下しています",
        "body": "カフェイン残量: {level:.1f}mg/L\n推定集中力: {focus}"
    },
    {
        "title": "通知: カフェイン摂取推奨",
        "body": "血中カフェイン: {level:.1f}mg/L\nコーヒー{cups}杯相当"
    }
]

FOCUS_LEVELS = ["高", "中", "低下中", "不明"]

LOG_FILE = "caffeine_alert.log"

def random_alert_message():
    msg = random.choice(ALERT_MESSAGES)
    level = random.uniform(0.5, 8.0)
    cups = random.randint(0, 3)
    minutes = random.randint(10, 60)
    focus = random.choice(FOCUS_LEVELS)
    return (
        msg["title"].format(level=level, cups=cups+1, minutes=minutes, focus=focus),
        msg["body"].format(level=level, cups=cups+1, minutes=minutes, focus=focus)
    )

def show_notification(title, message):
    if PLYER_AVAILABLE:
        notification.notify(title=title, message=message, timeout=5)
    else:
        if platform.system() == "Darwin":
            subprocess.call([
                'osascript', '-e', f'display notification "{message}" with title "{title}"'
            ])
        elif platform.system() == "Linux":
            subprocess.call([
                'notify-send', title, message])
        elif platform.system() == "Windows":
            print(f"[OS通知] {title}\n{message}")
        else:
            print(f"[通知] {title}\n{message}")

def log_alert(title, message):
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    with open(LOG_FILE, "a", encoding="utf-8") as f:
        f.write(f"[{timestamp}] {title}\n{message}\n\n")

def list_logs():
    try:
        with open(LOG_FILE, "r", encoding="utf-8") as f:
            print(f.read())
    except FileNotFoundError:
        print("ログファイルが存在しません。まだ通知は記録されていません。")

def summary_logs():
    try:
        with open(LOG_FILE, "r", encoding="utf-8") as f:
            lines = f.readlines()
        count = sum(1 for l in lines if l.startswith("["))
        print(f"合計通知回数: {count}")
    except FileNotFoundError:
        print("ログファイルが存在しません。")

def alert_once():
    title, message = random_alert_message()
    show_notification(title, message)
    log_alert(title, message)
    print(f"[OS通知] {title}\n{message}")

def alert_loop(interval=600, max_count=5):
    count = 0
    while count < max_count:
        delay = random.randint(interval//2, interval)
        time.sleep(delay)
        alert_once()
        count += 1

def parse_args():
    parser = argparse.ArgumentParser(
        description="ランダムなカフェイン残量通知を表示するスクリプト"
    )
    subparsers = parser.add_subparsers(dest="command")
    subparsers.required = True

    alert_parser = subparsers.add_parser("alert", help="1回だけカフェイン通知を表示")
    loop_parser = subparsers.add_parser("loop", help="一定間隔でランダム通知を繰り返す")
    loop_parser.add_argument("--interval", type=int, default=600, help="通知間隔(秒)")
    loop_parser.add_argument("--max", type=int, default=5, help="最大通知回数")
    log_parser = subparsers.add_parser("log", help="通知ログを表示")
    summary_parser = subparsers.add_parser("summary", help="通知回数のサマリを表示")
    return parser.parse_args()

def main():
    args = parse_args()
    if args.command == "alert":
        alert_once()
    elif args.command == "loop":
        alert_loop(interval=args.interval, max_count=args.max)
    elif args.command == "log":
        list_logs()
    elif args.command == "summary":
        summary_logs()
    else:
        print("不明なコマンドです。--help を参照してください。")

if __name__ == '__main__':
    main()
