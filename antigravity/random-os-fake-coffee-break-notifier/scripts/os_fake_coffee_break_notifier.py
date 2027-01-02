import sys
import os
import platform
import random
import time
import argparse
import subprocess
from datetime import datetime, timedelta

NOTIFICATIONS = [
    "[OS公式通知] コーヒーフィルター残量にご注意ください。",
    "[OS推奨] 今すぐ至福の珈琲抽出を。",
    "[警告] カフェイン不足による生産性低下を検出。",
    "[通知] システムがコーヒーブレイクを強く推奨しています。",
    "[OS公式] コーヒー派・紅茶派の平和的共存を確認しました。",
    "[警告] マグカップの空き容量が不足しています。",
    "[通知] 本日の推奨ブレンド：謎の深煎り。",
    "[OS推奨] そろそろカフェイン補給タイムです。",
    "[通知] 謎のOSがコーヒーブレイクを要求しています。",
    "[警告] コーヒー豆の在庫が危険水域です。"
]

HISTORY_FILE = os.path.expanduser("~/.os_fake_coffee_break_history.log")


def notify(message):
    system = platform.system()
    try:
        if system == "Darwin":
            # macOS: AppleScriptで通知
            script = f'display notification "{message}" with title "OS通知"'
            subprocess.run(["osascript", "-e", script], check=True)
        elif system == "Linux":
            # Linux: notify-send
            subprocess.run(["notify-send", "OS通知", message], check=True)
        elif system == "Windows":
            # Windows: powershell Toast通知
            ps_script = f"[Windows.UI.Notifications.ToastNotificationManager, Windows.UI.Notifications, ContentType = WindowsRuntime] > $null; " \
                       f"$template = [Windows.UI.Notifications.ToastNotificationManager]::GetTemplateContent([Windows.UI.Notifications.ToastTemplateType]::ToastText02); " \
                       f"$textNodes = $template.GetElementsByTagName('text'); " \
                       f"$textNodes[0].AppendChild($template.CreateTextNode('OS通知')) > $null; " \
                       f"$textNodes[1].AppendChild($template.CreateTextNode('{message}')) > $null; " \
                       f"$toast = [Windows.UI.Notifications.ToastNotification]::new($template); " \
                       f"$notifier = [Windows.UI.Notifications.ToastNotificationManager]::CreateToastNotifier('CoffeeBreak'); " \
                       f"$notifier.Show($toast);"
            subprocess.run(["powershell", "-Command", ps_script], check=True)
        else:
            # 未対応OSは標準出力
            print(message)
    except Exception as e:
        print(f"通知エラー: {e}\n{message}")


def random_message():
    return random.choice(NOTIFICATIONS)


def log_history(message):
    try:
        with open(HISTORY_FILE, "a", encoding="utf-8") as f:
            f.write(f"{datetime.now().isoformat()}\t{message}\n")
    except Exception as e:
        print(f"履歴保存エラー: {e}")


def show_notification():
    message = random_message()
    notify(message)
    log_history(message)
    return message


def list_history(limit=10):
    try:
        with open(HISTORY_FILE, "r", encoding="utf-8") as f:
            lines = f.readlines()
        if limit:
            lines = lines[-limit:]
        for line in lines:
            print(line.strip())
    except FileNotFoundError:
        print("履歴がありません。")


def summary():
    try:
        with open(HISTORY_FILE, "r", encoding="utf-8") as f:
            lines = f.readlines()
        count = len(lines)
        last = lines[-1] if lines else None
        print(f"通知履歴: {count}件")
        if last:
            print(f"最新: {last.strip()}")
    except FileNotFoundError:
        print("履歴がありません。")


def auto_mode(interval=1800, session=3):
    print(f"自動モード: {interval}秒ごとに{session}回通知します。Ctrl+Cで中断できます。")
    for i in range(session):
        msg = show_notification()
        print(f"[{i+1}/{session}] {msg}")
        if i < session - 1:
            try:
                time.sleep(interval)
            except KeyboardInterrupt:
                print("\n自動モードを中断しました。")
                break


def parse_args():
    parser = argparse.ArgumentParser(description="OS風コーヒーブレイク通知スクリプト")
    subparsers = parser.add_subparsers(dest="command")

    subparsers.add_parser("notify", help="ランダム通知を即時表示")
    auto_parser = subparsers.add_parser("auto", help="一定間隔で複数回通知")
    auto_parser.add_argument("-i", "--interval", type=int, default=1800, help="通知間隔(秒)")
    auto_parser.add_argument("-n", "--session", type=int, default=3, help="通知回数")
    subparsers.add_parser("list", help="通知履歴を表示")
    subparsers.add_parser("summary", help="通知履歴のサマリ表示")
    return parser.parse_args()


def main():
    args = parse_args()
    if args.command == "notify" or args.command is None:
        # デフォルトはnotify
        show_notification()
    elif args.command == "auto":
        auto_mode(interval=args.interval, session=args.session)
    elif args.command == "list":
        list_history()
    elif args.command == "summary":
        summary()
    else:
        print("不明なコマンドです。--help を参照してください。")

if __name__ == "__main__":
    main()
