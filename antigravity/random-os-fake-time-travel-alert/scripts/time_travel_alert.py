import sys
import random
import argparse
import os
import platform
import time

try:
    import notify2
except ImportError:
    notify2 = None

ALERT_MESSAGES = [
    "[OS警告] システムが1985年にワープ中…",
    "[タイムトラベル警告] 未来からの干渉を検知しました。",
    "[時空警告] あなたのファイル名が昭和風に自動変換されます。",
    "[OS通知] 本日は令和99年4月31日です。",
    "[警告] 時空の歪みにより一部コマンドが江戸時代仕様となります。",
    "[未来通知] あなたの作業履歴がAI博物館に展示されました。",
    "[警告] システムクロックが西暦2525年にジャンプしました。",
    "[OS警告] タイムトンネルが開通しました。安全な場所で作業を続行してください。",
    "[未来警告] このコマンドは令和50年以降でのみサポートされます。",
    "[OS通知] システムが昭和から令和へ時空転送中…",
    "[時空警告] ファイルシステムに縄文時代の痕跡を検出しました。",
    "[未来通知] あなたのターミナルは現在、パラレルワールドで稼働中です。"
]

HISTORY_FILE = os.path.expanduser("~/.time_travel_alert_history")


def show_notification(message):
    system = platform.system()
    if system == "Linux" and notify2:
        notify2.init("TimeTravelAlert")
        n = notify2.Notification("タイムトラベル警告", message)
        n.show()
    elif system == "Darwin":
        os.system(f"osascript -e 'display notification \"{message}\" with title \"タイムトラベル警告\"'")
    elif system == "Windows":
        try:
            from win10toast import ToastNotifier
            toaster = ToastNotifier()
            toaster.show_toast("タイムトラベル警告", message, duration=5)
        except ImportError:
            print(message)
    else:
        print(message)


def log_history(message):
    try:
        with open(HISTORY_FILE, "a", encoding="utf-8") as f:
            f.write(f"{time.strftime('%Y-%m-%d %H:%M:%S')} {message}\n")
    except Exception as e:
        pass  # 履歴保存失敗は無視


def list_history():
    if not os.path.exists(HISTORY_FILE):
        print("No alert history found.")
        return
    with open(HISTORY_FILE, "r", encoding="utf-8") as f:
        lines = f.readlines()
    for line in lines:
        print(line.strip())


def summary_history():
    if not os.path.exists(HISTORY_FILE):
        print("No alert history found.")
        return
    with open(HISTORY_FILE, "r", encoding="utf-8") as f:
        lines = f.readlines()
    print(f"Total alerts: {len(lines)}")
    years = {}
    for line in lines:
        if len(line) > 10:
            year = line[:4]
            years[year] = years.get(year, 0) + 1
    for y, cnt in sorted(years.items()):
        print(f"{y}: {cnt} alerts")


def trigger_alert():
    message = random.choice(ALERT_MESSAGES)
    show_notification(message)
    log_history(message)
    print(message)


def parse_args():
    parser = argparse.ArgumentParser(description="Random OS Fake Time Travel Alert")
    subparsers = parser.add_subparsers(dest="command")

    subparsers.add_parser("alert", help="ランダムなタイムトラベル警告を表示")
    subparsers.add_parser("list", help="警告履歴を一覧表示")
    subparsers.add_parser("summary", help="警告履歴のサマリーを表示")
    return parser.parse_args()


def main():
    args = parse_args()
    if args.command == "alert" or args.command is None:
        trigger_alert()
    elif args.command == "list":
        list_history()
    elif args.command == "summary":
        summary_history()
    else:
        print("Unknown command.")

if __name__ == '__main__':
    main()
