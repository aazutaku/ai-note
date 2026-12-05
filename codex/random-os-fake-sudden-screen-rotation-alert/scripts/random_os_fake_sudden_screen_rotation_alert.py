import sys
import os
import random
import time
import argparse
import platform
import subprocess
from typing import List

NOTIFICATIONS = [
    "警告：90度回転モード突入まで残り2分",
    "OSが縦画面推奨中です。横画面は非推奨となりました",
    "本日、画面が逆さになる可能性を検知しました",
    "画面回転ロックが一時的に解除されました",
    "システムが画面反転モードを準備中です",
    "警告：画面回転センサーが異常値を検出しました",
    "OS公式：画面が自動的に90度回転する場合があります",
    "注意：画面の上下が一時的に入れ替わる可能性があります",
    "画面回転モードがONになりました（解除方法：ありません）",
    "OSがランダム回転フェーズに入りました。心の準備をしてください"
]

HISTORY_FILE = os.path.expanduser("~/.fake_screen_rotation_alert_history.log")


def send_notification(message: str):
    system = platform.system()
    try:
        if system == "Darwin":  # macOS
            subprocess.run([
                "osascript", "-e",
                f'display notification "{message}" with title "OS通知"'
            ], check=True)
        elif system == "Linux":
            # Try notify-send (freedesktop)
            subprocess.run([
                "notify-send", "OS通知", message], check=True)
        elif system == "Windows":
            import ctypes
            from ctypes import wintypes
            # Use Toast notification via powershell
            script = f"[Windows.UI.Notifications.ToastNotificationManager, Windows.UI.Notifications, ContentType = WindowsRuntime] > $null; " \
                     f"$template = [Windows.UI.Notifications.ToastNotificationManager]::GetTemplateContent([Windows.UI.Notifications.ToastTemplateType]::ToastText02); " \
                     f"$textNodes = $template.GetElementsByTagName(\"text\"); " \
                     f"$textNodes.Item(0).AppendChild($template.CreateTextNode(\"OS通知\")) > $null; " \
                     f"$textNodes.Item(1).AppendChild($template.CreateTextNode(\"{message}\")) > $null; " \
                     f"$toast = [Windows.UI.Notifications.ToastNotification]::new($template); " \
                     f"$notifier = [Windows.UI.Notifications.ToastNotificationManager]::CreateToastNotifier(\"FakeScreenRotation\"); " \
                     f"$notifier.Show($toast)"
            subprocess.run(["powershell", "-Command", script], check=True)
        else:
            print(f"[OS通知] {message}")
    except Exception as e:
        print(f"[OS通知] {message} (通知API失敗: {e})")


def log_history(message: str):
    try:
        with open(HISTORY_FILE, "a", encoding="utf-8") as f:
            f.write(f"{time.strftime('%Y-%m-%d %H:%M:%S')} {message}\n")
    except Exception:
        pass


def list_history(limit: int = 10):
    try:
        with open(HISTORY_FILE, "r", encoding="utf-8") as f:
            lines = f.readlines()
            for line in lines[-limit:]:
                print(line.strip())
    except FileNotFoundError:
        print("履歴ファイルがありません。まだ通知が発動していません。")


def summary_history():
    try:
        with open(HISTORY_FILE, "r", encoding="utf-8") as f:
            lines = f.readlines()
            print(f"合計通知回数: {len(lines)}")
            counts = {}
            for line in lines:
                for msg in NOTIFICATIONS:
                    if msg in line:
                        counts[msg] = counts.get(msg, 0) + 1
            print("通知ごとの発動回数:")
            for msg, cnt in sorted(counts.items(), key=lambda x: -x[1]):
                print(f"  {msg}: {cnt}")
    except FileNotFoundError:
        print("履歴ファイルがありません。")


def random_alert():
    message = random.choice(NOTIFICATIONS)
    send_notification(message)
    log_history(message)
    print(f"[OS通知] {message}")


def main():
    parser = argparse.ArgumentParser(description="謎のOS画面回転警告ジョーク通知スクリプト")
    subparsers = parser.add_subparsers(dest="command")

    subparsers.add_parser("alert", help="ランダムな画面回転警告通知を表示")
    subparsers.add_parser("list", help="通知履歴を表示 (直近10件)")
    subparsers.add_parser("summary", help="通知履歴のサマリを表示")

    parser.add_argument("--repeat", type=int, default=1, help="連続で通知する回数 (デバッグ用)")
    parser.add_argument("--interval", type=float, default=2.0, help="連続通知時のインターバル(秒)")

    args = parser.parse_args()

    if args.command == "alert" or args.command is None:
        for _ in range(args.repeat):
            random_alert()
            if args.repeat > 1:
                time.sleep(args.interval)
    elif args.command == "list":
        list_history()
    elif args.command == "summary":
        summary_history()
    else:
        parser.print_help()

if __name__ == '__main__':
    main()
