import sys
import random
import argparse
import platform
import subprocess
from typing import List

try:
    from plyer import notification
    HAS_PLYER = True
except ImportError:
    HAS_PLYER = False

LEGENDARY_MESSAGES = [
    "クリップボードに未知の古代文字列が記録されました。",
    "本日あなたは“Ctrl+Cマスター”に認定されました。",
    "伝説のコピー呪文が発動しました。世界がざわめきます。",
    "クリップボードに神話級の断片が保存されました。",
    "あなたのコピペは時空を超えました。",
    "OSの深層から神託: コピーの儀式が完了しました。",
    "伝説のクリップボードが覚醒しました。",
    "あなたのコピー操作が神話に刻まれました。",
    "クリップボードに封印されし力が解放されました。",
    "世界初、神々のペーストが許可されました。"
]

TRIGGER_KEYWORDS = [
    "copy", "clipboard", "Ctrl+C", "paste", "buffer", "selection"
]

def pick_legendary_message() -> str:
    return random.choice(LEGENDARY_MESSAGES)

def send_os_notification(title: str, message: str):
    sys_platform = platform.system()
    if HAS_PLYER:
        try:
            notification.notify(title=title, message=message, timeout=5)
            return
        except Exception:
            pass
    # Fallbacks
    if sys_platform == "Darwin":  # macOS
        try:
            subprocess.run([
                "osascript", "-e",
                f'display notification "{message}" with title "{title}"'
            ], check=True)
        except Exception:
            print(f"[{title}] {message}")
    elif sys_platform == "Linux":
        try:
            subprocess.run([
                "notify-send", title, message], check=True)
        except Exception:
            print(f"[{title}] {message}")
    elif sys_platform == "Windows":
        try:
            import ctypes
            ctypes.windll.user32.MessageBoxW(0, message, title, 0x40)
        except Exception:
            print(f"[{title}] {message}")
    else:
        print(f"[{title}] {message}")

def trigger_alert():
    msg = pick_legendary_message()
    send_os_notification("伝説のOS通知", msg)
    print(f"[伝説のOS通知] {msg}")

def check_keywords_in_text(text: str) -> bool:
    text_l = text.lower()
    return any(k.lower() in text_l for k in TRIGGER_KEYWORDS)

def log_event(event: str):
    try:
        with open("legendary_clipboard_alert.log", "a", encoding="utf-8") as f:
            f.write(event + "\n")
    except Exception:
        pass

def list_log():
    try:
        with open("legendary_clipboard_alert.log", "r", encoding="utf-8") as f:
            lines = f.readlines()
        for line in lines:
            print(line.strip())
    except FileNotFoundError:
        print("No log found.")

def summary_log():
    try:
        with open("legendary_clipboard_alert.log", "r", encoding="utf-8") as f:
            lines = f.readlines()
        print(f"Total legendary alerts: {len(lines)}")
    except FileNotFoundError:
        print("No log found.")

def main():
    parser = argparse.ArgumentParser(description="伝説のクリップボード通知Skill")
    subparsers = parser.add_subparsers(dest="command")

    trigger_parser = subparsers.add_parser("trigger", help="伝説通知を即時発火")
    trigger_parser.add_argument("--log", action="store_true", help="発火イベントをログに記録")

    check_parser = subparsers.add_parser("check", help="テキストにキーワードが含まれる場合のみ通知")
    check_parser.add_argument("text", type=str, help="チェック対象テキスト")
    check_parser.add_argument("--log", action="store_true", help="発火イベントをログに記録")

    list_parser = subparsers.add_parser("list", help="通知ログを一覧表示")
    summary_parser = subparsers.add_parser("summary", help="通知発火回数を集計")

    args = parser.parse_args()
    if args.command == "trigger":
        trigger_alert()
        if getattr(args, "log", False):
            log_event("triggered: " + pick_legendary_message())
    elif args.command == "check":
        if check_keywords_in_text(args.text):
            trigger_alert()
            if getattr(args, "log", False):
                log_event(f"check: {args.text}")
        else:
            print("No legendary keywords detected.")
    elif args.command == "list":
        list_log()
    elif args.command == "summary":
        summary_log()
    else:
        parser.print_help()

if __name__ == "__main__":
    main()
