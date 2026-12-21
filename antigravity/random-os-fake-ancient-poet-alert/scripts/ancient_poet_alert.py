import sys
import os
import random
import time
import platform
import subprocess
import argparse
from datetime import datetime

POEMS = [
    {"author": "杜甫", "text": "会当凌絶頂，一览众山小。"},
    {"author": "李白", "text": "天生我材必有用，千金散尽还复来。"},
    {"author": "王之涣", "text": "欲穷千里目，更上一层楼。"},
    {"author": "蘇軾", "text": "但願人長久，千里共嬋娟。"},
    {"author": "王勃", "text": "海内存知己，天涯若比邻。"},
    {"author": "陶淵明", "text": "采菊东篱下，悠然见南山。"},
    {"author": "白居易", "text": "野火烧不尽，春风吹又生。"},
    {"author": "孟浩然", "text": "春眠不觉晓，处处闻啼鸟。"},
    {"author": "謎の古代詩人", "text": "道阻且长，行则将至。"},
    {"author": "謎のOS公式", "text": "システムは詩で動く。"},
    {"author": "謎の詩人", "text": "コードは詩なり、詩は混沌なり。"},
    {"author": "古今東西の詩人", "text": "夜空に星が瞬くように、バグもまた輝く。"}
]

HISTORY_FILE = os.path.expanduser("~/.ancient_poet_alert_history")


def pick_random_poem():
    return random.choice(POEMS)


def notify_os(title, message):
    system = platform.system()
    try:
        if system == "Darwin":
            script = f'display notification "{message}" with title "{title}"'
            subprocess.run(["osascript", "-e", script], check=True)
        elif system == "Linux":
            subprocess.run(["notify-send", title, message], check=True)
        elif system == "Windows":
            try:
                from win10toast import ToastNotifier
                toaster = ToastNotifier()
                toaster.show_toast(title, message, duration=5)
            except ImportError:
                print("[Warn] win10toast not installed, falling back to terminal output.")
                print(f"[{title}] {message}")
        else:
            print(f"[{title}] {message}")
    except Exception as e:
        print(f"[Error] 通知失敗: {e}")
        print(f"[{title}] {message}")


def print_terminal_alert(poem):
    print()
    print("—— 古今東西の詩人があなたのコーディングを見守る ——")
    print(f'「{poem["text"]}」')
    print(f'    —— {poem["author"]}')
    print()


def log_history(poem):
    try:
        with open(HISTORY_FILE, 'a', encoding='utf-8') as f:
            timestamp = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
            f.write(f'{timestamp}\t{poem["author"]}\t{poem["text"]}\n')
    except Exception as e:
        print(f"[Warn] 履歴保存失敗: {e}")


def show_alert(mode="auto"):
    poem = pick_random_poem()
    title = f'{poem["author"]}より一言'
    message = poem["text"]
    if mode == "os":
        notify_os(title, message)
    elif mode == "terminal":
        print_terminal_alert(poem)
    else:  # auto
        # Try OS notify, fallback to terminal
        system = platform.system()
        if (system == "Linux" and shutil_which("notify-send")) or \
           (system == "Darwin" and shutil_which("osascript")) or \
           (system == "Windows"):
            notify_os(title, message)
        else:
            print_terminal_alert(poem)
    log_history(poem)


def shutil_which(cmd):
    """Simple shutil.which alternative."""
    for path in os.environ.get("PATH", "").split(os.pathsep):
        exe = os.path.join(path, cmd)
        if os.path.isfile(exe) and os.access(exe, os.X_OK):
            return exe
    return None


def list_history(count=10):
    try:
        with open(HISTORY_FILE, 'r', encoding='utf-8') as f:
            lines = f.readlines()
            for line in lines[-count:]:
                ts, author, text = line.strip().split('\t')
                print(f'[{ts}] {author}: {text}')
    except FileNotFoundError:
        print("履歴はまだありません。")


def summary_history():
    try:
        with open(HISTORY_FILE, 'r', encoding='utf-8') as f:
            lines = f.readlines()
            authors = {}
            for line in lines:
                _, author, _ = line.strip().split('\t')
                authors[author] = authors.get(author, 0) + 1
            print("== 通知出現回数 (作者別) ==")
            for author, count in sorted(authors.items(), key=lambda x: -x[1]):
                print(f'{author}: {count}回')
    except FileNotFoundError:
        print("履歴はまだありません。")


def main():
    parser = argparse.ArgumentParser(description="謎のOS公式・古代詩人警句通知スクリプト")
    subparsers = parser.add_subparsers(dest="command")

    parser_alert = subparsers.add_parser("alert", help="今すぐ詩人の警句を通知する")
    parser_alert.add_argument("--mode", choices=["auto", "os", "terminal"], default="auto", help="通知方式")

    parser_list = subparsers.add_parser("list", help="通知履歴を表示する")
    parser_list.add_argument("--count", type=int, default=10, help="表示件数")

    parser_summary = subparsers.add_parser("summary", help="通知履歴のサマリを表示する")

    args = parser.parse_args()

    if args.command == "alert":
        show_alert(args.mode)
    elif args.command == "list":
        list_history(args.count)
    elif args.command == "summary":
        summary_history()
    else:
        parser.print_help()

if __name__ == "__main__":
    main()
