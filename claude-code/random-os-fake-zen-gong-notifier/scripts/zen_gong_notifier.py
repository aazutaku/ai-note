import sys
import os
import random
import time
import argparse
import platform
import subprocess
from typing import List

ZEN_MESSAGES = [
    "今こそ一息、無の境地へ。",
    "思考の波を静めよ。",
    "バグを手放しなさい。",
    "あなたのコードは、あなたの心。",
    "ただ在れ。",
    "静寂に耳を澄ませよ。",
    "一行ごとに呼吸せよ。",
    "焦りはバグの母。",
    "空白の中に真理がある。",
    "今この瞬間に集中せよ。",
    "雑念を捨てよ。",
    "目的を忘れよ、ただ書け。",
    "何もしないことも進捗である。",
    "コードは流れ、心も流れる。"
]

TRIGGER_KEYWORDS = ["休憩", "集中", "無心", "疲れた", "一息", "break", "zen", "meditate", "calm", "rest"]

SEPARATOR = "──────────────"


def play_gong():
    """
    Play a system notification sound (if possible).
    """
    sysname = platform.system()
    try:
        if sysname == "Darwin":  # macOS
            subprocess.run(["afplay", "/System/Library/Sounds/Glass.aiff"], check=False)
        elif sysname == "Linux":
            # Try paplay or aplay
            if os.path.exists("/usr/bin/paplay"):
                subprocess.run(["paplay", "/usr/share/sounds/freedesktop/stereo/complete.oga"], check=False)
            elif os.path.exists("/usr/bin/aplay"):
                subprocess.run(["aplay", "/usr/share/sounds/alsa/Front_Center.wav"], check=False)
        elif sysname == "Windows":
            import winsound
            winsound.MessageBeep()
    except Exception:
        pass  # Sound is optional


def show_notification(message: str):
    """
    Show desktop notification if possible, else print to stdout.
    """
    sysname = platform.system()
    title = "OS Zen Gong"
    try:
        if sysname == "Darwin":
            subprocess.run([
                "osascript", "-e",
                f'display notification "{message}" with title "{title}"'
            ], check=False)
        elif sysname == "Linux":
            subprocess.run([
                "notify-send", title, message
            ], check=False)
        elif sysname == "Windows":
            # Use Toast notification via PowerShell
            script = f"[Windows.UI.Notifications.ToastNotificationManager, Windows.UI.Notifications, ContentType = WindowsRuntime] > $null; " \
                     f"$template = [Windows.UI.Notifications.ToastNotificationManager]::GetTemplateContent([Windows.UI.Notifications.ToastTemplateType]::ToastText02); " \
                     f"$template.GetElementsByTagName('text')[0].AppendChild($template.CreateTextNode('{title}')) > $null; " \
                     f"$template.GetElementsByTagName('text')[1].AppendChild($template.CreateTextNode('{message}')) > $null; " \
                     f"$toast = [Windows.UI.Notifications.ToastNotification]::new($template); " \
                     f"[Windows.UI.Notifications.ToastNotificationManager]::CreateToastNotifier('ZenGong').Show($toast)"
            subprocess.run(["powershell", "-Command", script], check=False)
        else:
            print(f"[{title}] {message}\n{SEPARATOR}")
    except Exception:
        print(f"[{title}] {message}\n{SEPARATOR}")


def random_zen_message() -> str:
    return random.choice(ZEN_MESSAGES)


def notify_once():
    msg = random_zen_message()
    play_gong()
    show_notification(msg)
    print(f"[OS Zen Gong] {msg}\n{SEPARATOR}")


def notify_loop(duration_min=10, interval_min=1, interval_max=4):
    """
    Run random notifications for duration_min minutes, at random intervals.
    """
    end_time = time.time() + duration_min * 60
    while time.time() < end_time:
        notify_once()
        sleep_sec = random.randint(interval_min * 60, interval_max * 60)
        time.sleep(sleep_sec)


def detect_trigger_in_text(text: str) -> bool:
    for kw in TRIGGER_KEYWORDS:
        if kw.lower() in text.lower():
            return True
    return False


def main():
    parser = argparse.ArgumentParser(description="謎のOS公式・禅の鐘通知をランダムに鳴らします。")
    subparsers = parser.add_subparsers(dest="command")

    parser_once = subparsers.add_parser("once", help="1回だけ禅の鐘通知を鳴らす")
    parser_loop = subparsers.add_parser("loop", help="10分間、ランダムな間隔で通知を鳴らす")
    parser_loop.add_argument("--min", type=int, default=10, help="通知を鳴らす合計分数 (デフォルト10分)")
    parser_loop.add_argument("--interval-min", type=int, default=1, help="通知間隔の最小分 (デフォルト1分)")
    parser_loop.add_argument("--interval-max", type=int, default=4, help="通知間隔の最大分 (デフォルト4分)")
    parser_detect = subparsers.add_parser("detect", help="テキストにトリガーワードが含まれるか判定")
    parser_detect.add_argument("text", type=str, help="判定するテキスト")

    args = parser.parse_args()

    if args.command == "once":
        notify_once()
    elif args.command == "loop":
        notify_loop(duration_min=args.min, interval_min=args.interval_min, interval_max=args.interval_max)
    elif args.command == "detect":
        if detect_trigger_in_text(args.text):
            print("トリガーワードを検出しました。禅の鐘を鳴らします。")
            notify_once()
        else:
            print("トリガーワードは検出されませんでした。")
    else:
        parser.print_help()

if __name__ == '__main__':
    main()
