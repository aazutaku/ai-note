import sys
import os
import time
import random
import argparse
import platform
import subprocess
from pathlib import Path

ZEN_QUOTES = [
    "今こそ一息、無の境地へ",
    "考えるな、感じろ。",
    "バグもまた人生。",
    "無心でコードを書け。",
    "静寂の中に答えがある。",
    "エラーもまた道。",
    "思考を止めよ、ただ在れ。",
    "禅はデバッグなり。",
    "一行一行が修行。",
    "道は自ら切り開け。",
    "何もせず、すべてを成せ。",
    "今この瞬間に集中せよ。",
    "コードも心もシンプルに。",
    "迷いはバグの母。",
    "一度手を止めて深呼吸。"
]

GONG_SOUNDS = [
    # wavファイルパスやOS標準ベル音
    "/System/Library/Sounds/Glass.aiff",  # macOS
    "/usr/share/sounds/freedesktop/stereo/complete.oga",  # Linux (例)
    None  # テキストベル
]

LAST_NOTIFY_PATH = Path.home() / ".zen_gong_last_notify"
NOTIFY_INTERVAL_SEC = 60


def can_notify():
    if not LAST_NOTIFY_PATH.exists():
        return True
    try:
        last = float(LAST_NOTIFY_PATH.read_text())
        return (time.time() - last) > NOTIFY_INTERVAL_SEC
    except Exception:
        return True

def update_notify_time():
    try:
        LAST_NOTIFY_PATH.write_text(str(time.time()))
    except Exception:
        pass

def get_random_quote():
    return random.choice(ZEN_QUOTES)

def get_platform():
    return platform.system().lower()

def notify_desktop(title, message):
    plat = get_platform()
    try:
        if plat == "darwin":
            # macOS
            script = f'display notification "{message}" with title "{title}"'
            subprocess.run(["osascript", "-e", script], check=False)
        elif plat == "linux":
            subprocess.run(["notify-send", title, message], check=False)
        elif plat == "windows":
            # Windows 10+ Toast notification
            try:
                import win10toast
                toaster = win10toast.ToastNotifier()
                toaster.show_toast(title, message, duration=5)
            except ImportError:
                print("[WARN] win10toast not installed. Falling back to terminal output.")
                print(f"[{title}] {message}")
        else:
            print(f"[{title}] {message}")
    except Exception as e:
        print(f"[ERROR] 通知失敗: {e}")
        print(f"[{title}] {message}")

def play_gong():
    plat = get_platform()
    # OS標準サウンドを試す
    if plat == "darwin":
        sound_file = GONG_SOUNDS[0]
        if os.path.exists(sound_file):
            subprocess.run(["afplay", sound_file], check=False)
            return
    elif plat == "linux":
        sound_file = GONG_SOUNDS[1]
        if os.path.exists(sound_file):
            subprocess.run(["paplay", sound_file], check=False)
            return
    # テキストベル (端末)
    print("(ゴーン…)")
    sys.stdout.flush()
    try:
        print("\a", end="")
        sys.stdout.flush()
    except Exception:
        pass

def zen_gong_notify():
    if not can_notify():
        print("[INFO] 通知間隔内のためスキップします。")
        return
    quote = get_random_quote()
    title = "OS Zen Notifier"
    print(f"[{title}] 禅の鐘が鳴ります…\n{quote}")
    notify_desktop(title, quote)
    play_gong()
    update_notify_time()

def list_quotes():
    print("--- 登録済み禅フレーズ一覧 ---")
    for q in ZEN_QUOTES:
        print(q)

def reset_notify_time():
    if LAST_NOTIFY_PATH.exists():
        LAST_NOTIFY_PATH.unlink()
    print("通知タイマーをリセットしました。")

def main():
    parser = argparse.ArgumentParser(description="random-os-fake-zen-gong-notifier")
    subparsers = parser.add_subparsers(dest="command")

    parser_notify = subparsers.add_parser("notify", help="禅の鐘を鳴らす")
    parser_list = subparsers.add_parser("list", help="禅フレーズ一覧を表示")
    parser_reset = subparsers.add_parser("reset", help="通知タイマーをリセット")

    args = parser.parse_args()
    if args.command == "notify" or args.command is None:
        zen_gong_notify()
    elif args.command == "list":
        list_quotes()
    elif args.command == "reset":
        reset_notify_time()
    else:
        parser.print_help()

if __name__ == '__main__':
    main()
