import os
import sys
import random
import platform
import argparse
import subprocess

try:
    import notify2  # Linux
except ImportError:
    notify2 = None
try:
    import pync  # macOS
except ImportError:
    pync = None
try:
    from win10toast import ToastNotifier  # Windows
except ImportError:
    ToastNotifier = None

MYSTERY_MESSAGES = [
    "本日、コーヒー豆の精霊があなたを見守っています。",
    "OSの神託: 今日のキーボードはややツンデレ。",
    "システムの気まぐれで、今日は幸運が舞い込むかも。",
    "本日の推奨: 3回深呼吸してからEnterキーを。",
    "あなたのマウスが密かに応援しています。",
    "OSの裏側で、謎のプロセスが踊っています。",
    "今日のファイル保存は、なぜかスムーズ。",
    "謎のOS公式: Ctrl+Cは今日もあなたの味方。",
    "起動の儀式: 一杯の水をどうぞ。",
    "今日のラッキーコマンド: ls -la"
]

ALERT_TITLE = "OS公式謎アラート"


def pick_random_message():
    return random.choice(MYSTERY_MESSAGES)


def show_terminal_alert(message):
    print(f"[{ALERT_TITLE}] {message}")


def show_linux_notification(message):
    if notify2 is not None:
        try:
            notify2.init("Mystery Morning Alert")
            n = notify2.Notification(ALERT_TITLE, message)
            n.show()
        except Exception as e:
            show_terminal_alert(f"(通知失敗) {message}")
    else:
        show_terminal_alert(message)


def show_mac_notification(message):
    if pync is not None:
        try:
            pync.notify(message, title=ALERT_TITLE)
        except Exception:
            show_terminal_alert(f"(通知失敗) {message}")
    else:
        # fallback: AppleScript
        try:
            subprocess.run([
                "osascript", "-e",
                f'display notification "{message}" with title "{ALERT_TITLE}"'
            ], check=True)
        except Exception:
            show_terminal_alert(message)


def show_windows_notification(message):
    if ToastNotifier is not None:
        try:
            toaster = ToastNotifier()
            toaster.show_toast(ALERT_TITLE, message, duration=5, threaded=True)
        except Exception:
            show_terminal_alert(f"(通知失敗) {message}")
    else:
        show_terminal_alert(message)


def show_notification(message):
    system = platform.system()
    if system == "Linux":
        show_linux_notification(message)
    elif system == "Darwin":
        show_mac_notification(message)
    elif system == "Windows":
        show_windows_notification(message)
    else:
        show_terminal_alert(message)


def list_messages():
    print("=== Mystery Alert Messages ===")
    for idx, msg in enumerate(MYSTERY_MESSAGES, 1):
        print(f"{idx:2d}: {msg}")


def summary():
    print(f"Total mystery messages: {len(MYSTERY_MESSAGES)}")
    print(f"Notification title: {ALERT_TITLE}")
    print(f"Supported platforms: Linux, macOS, Windows (fallback: terminal)")
    print(f"No persistent data or logs are saved.")


def main():
    parser = argparse.ArgumentParser(
        description="Emit a random OS official-style mystery morning alert."
    )
    subparsers = parser.add_subparsers(dest="command", help="sub-command help")

    parser_log = subparsers.add_parser("log", help="Show a random alert (default)")
    parser_list = subparsers.add_parser("list", help="List all possible messages")
    parser_summary = subparsers.add_parser("summary", help="Show summary info")

    args = parser.parse_args()

    if args.command == "list":
        list_messages()
    elif args.command == "summary":
        summary()
    else:
        message = pick_random_message()
        show_notification(message)

if __name__ == "__main__":
    main()
