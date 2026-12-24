import sys
import os
import random
import time
import argparse
import platform
import subprocess
from typing import List

GHOST_MESSAGES = [
    "デスクトップ上で未確認の心霊現象が検出されました。",
    "あなたのカーソルが勝手に動き出しそうです。ご注意ください。",
    "ファイル名が勝手に変わる気配を感じます。",
    "画面の端に謎の影が現れる可能性があります。",
    "予期せぬウィンドウが出現する恐れがあります。",
    "入力したはずの文字が消えるかもしれません。",
    "マウスの動きに違和感を感じませんか？",
    "見覚えのないファイルが現れる可能性があります。",
    "今夜、あなたのPCに何かが起こるかもしれません。",
    "システム音が勝手に鳴り出すかもしれません。",
    "キーボードが勝手にタイプされる気配がします。",
    "タスクバーに謎のアイコンが現れるかもしれません。",
    "ウィンドウが勝手に閉じるかもしれません。",
    "壁紙が勝手に変わるかもしれません。",
    "未保存のファイルが消える予感がします。"
]

KEYWORDS = ["心霊", "幽霊", "怖い", "ポルターガイスト", "謎の現象", "怪奇", "ホラー", "オカルト"]

LOG_FILE = os.path.expanduser("~/.ghost_alert_log.txt")


def select_random_message() -> str:
    return random.choice(GHOST_MESSAGES)


def send_notification(message: str):
    system = platform.system()
    try:
        if system == "Darwin":
            # macOS
            script = f'display notification "{message}" with title "OS警告"'
            subprocess.run(["osascript", "-e", script], check=True)
        elif system == "Linux":
            # Linux (notify-send)
            subprocess.run(["notify-send", "OS警告", message], check=True)
        elif system == "Windows":
            # Windows (powershell toast)
            powershell_script = f'[Windows.UI.Notifications.ToastNotificationManager, Windows.UI.Notifications, ContentType = WindowsRuntime] > $null; '
            powershell_script += f'$template = [Windows.UI.Notifications.ToastNotificationManager]::GetTemplateContent(0); '
            powershell_script += f'$template.GetElementsByTagName("text")[0].AppendChild($template.CreateTextNode("OS警告")) > $null; '
            powershell_script += f'$template.GetElementsByTagName("text")[1].AppendChild($template.CreateTextNode("{message}")) > $null; '
            powershell_script += f'$toast = [Windows.UI.Notifications.ToastNotification]::new($template); '
            powershell_script += f'$notifier = [Windows.UI.Notifications.ToastNotificationManager]::CreateToastNotifier("GhostAlert"); '
            powershell_script += f'$notifier.Show($toast)'
            subprocess.run(["powershell", "-Command", powershell_script], check=True)
        else:
            print(f"[OS警告] {message}")
    except Exception as e:
        print(f"[OS警告] {message} (通知失敗: {e})")


def log_message(message: str):
    try:
        with open(LOG_FILE, "a", encoding="utf-8") as f:
            f.write(f"{time.strftime('%Y-%m-%d %H:%M:%S')} - {message}\n")
    except Exception:
        pass


def list_log():
    if not os.path.exists(LOG_FILE):
        print("ログがありません。")
        return
    with open(LOG_FILE, "r", encoding="utf-8") as f:
        print(f.read())


def summary_log():
    if not os.path.exists(LOG_FILE):
        print("ログがありません。")
        return
    count = 0
    with open(LOG_FILE, "r", encoding="utf-8") as f:
        for _ in f:
            count += 1
    print(f"これまでに {count} 回の心霊警告が発生しました。")


def run_alert():
    message = select_random_message()
    send_notification(message)
    log_message(message)
    print(f"[OS警告] {message}")


def check_keywords(text: str) -> bool:
    return any(keyword in text for keyword in KEYWORDS)


def main():
    parser = argparse.ArgumentParser(description="random-os-fake-desktop-ghost-alert")
    subparsers = parser.add_subparsers(dest="command")

    alert_parser = subparsers.add_parser("alert", help="心霊現象警告を即座に表示")
    alert_parser.add_argument("--text", type=str, help="キーワード検出用テキスト")

    list_parser = subparsers.add_parser("list", help="警告ログを表示")
    summary_parser = subparsers.add_parser("summary", help="警告回数のサマリを表示")

    args = parser.parse_args()

    if args.command == "alert":
        if args.text and check_keywords(args.text):
            run_alert()
        elif not args.text:
            run_alert()
        else:
            print("キーワードが検出されませんでした。")
    elif args.command == "list":
        list_log()
    elif args.command == "summary":
        summary_log()
    else:
        parser.print_help()

if __name__ == '__main__':
    main()
