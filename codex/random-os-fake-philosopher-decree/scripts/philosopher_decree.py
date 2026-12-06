import random
import sys
import argparse
import platform
import subprocess
import time
from typing import List

PHILOSOPHERS = [
    ("ソクラテス", [
        "Ctrl+Zは人生の一時停止である。",
        "未検証のコードは生きるに値せず。",
        "エラーは自分を知る最良の機会だ。"
    ]),
    ("カント", [
        "今日のバグは現象界の産物なり。",
        "条件分岐は理性のカテゴリーである。",
        "仕様書なき実装は盲目である。"
    ]),
    ("ニーチェ", [
        "ls -laに真理を見よ。",
        "main関数を書けぬ者は滅びよ。",
        "デバッグこそ力への意志だ。"
    ]),
    ("プラトン", [
        "仮想環境こそイデア界の反映。",
        "print文は洞窟の影にすぎぬ。",
        "真の型はイデア界にのみ存在する。"
    ]),
    ("デカルト", [
        "私はバグる、ゆえに私はある。",
        "try-except、されどcatchせず。",
        "思考するコードこそ存在する。"
    ]),
    ("パスカル", [
        "人はif文とelse文の間の葦である。",
        "乱数は神のみぞ知る。",
        "while True: それが人間だ。"
    ]),
    ("ヘーゲル", [
        "バグと修正、その弁証法が進歩を生む。",
        "仕様は常に止揚される。",
        "すべてのコードは統合されるべきだ。"
    ]),
    ("ラッセル", [
        "集合の中の集合、それが依存関係である。",
        "型エラーはパラドックスの兆し。",
        "無限ループの悩みは哲学的である。"
    ])
]

NOTIFY_COMMANDS = {
    'Linux': ['notify-send', '{title}', '{message}'],
    'Darwin': ['osascript', '-e', 'display notification "{message}" with title "{title}"'],
    'Windows': None  # Windows通知は後述
}

TERMINAL_PREFIX = '[哲学的OS通知]'

HISTORY: List[str] = []


def choose_decree() -> str:
    philosopher, decrees = random.choice(PHILOSOPHERS)
    decree = random.choice(decrees)
    return f"{philosopher}曰く: {decree}"


def send_desktop_notification(title: str, message: str):
    system = platform.system()
    if system in NOTIFY_COMMANDS and NOTIFY_COMMANDS[system]:
        cmd_template = NOTIFY_COMMANDS[system]
        cmd = [arg.replace('{title}', title).replace('{message}', message) for arg in cmd_template]
        try:
            subprocess.run(cmd, check=True)
        except Exception as e:
            print(f"通知失敗: {e}")
    elif system == 'Windows':
        try:
            import win10toast
            toaster = win10toast.ToastNotifier()
            toaster.show_toast(title, message, duration=5)
        except ImportError:
            print("win10toastが未インストールです。pip install win10toast を実行してください。")
    else:
        print(f"{TERMINAL_PREFIX}\n{message}")


def print_terminal_notification(message: str):
    print(f"{TERMINAL_PREFIX}\n{message}")


def log_decree(message: str):
    HISTORY.append(message)


def random_decree_action(desktop: bool = True, terminal: bool = True, log: bool = True):
    decree = choose_decree()
    if desktop:
        send_desktop_notification("哲学的OS通知", decree)
    if terminal:
        print_terminal_notification(decree)
    if log:
        log_decree(decree)


def list_history():
    if not HISTORY:
        print("通知履歴はありません。")
    else:
        for idx, msg in enumerate(HISTORY, 1):
            print(f"{idx}. {msg}")


def summary():
    print(f"合計{len(HISTORY)}件の哲学的通知が発行されました。")
    philosophers = set()
    for msg in HISTORY:
        for name, _ in PHILOSOPHERS:
            if name in msg:
                philosophers.add(name)
    print(f"登場した哲学者: {', '.join(philosophers) if philosophers else 'なし'}")


def parse_args():
    parser = argparse.ArgumentParser(description='哲学的OS勅令通知スクリプト')
    subparsers = parser.add_subparsers(dest='command', required=True)

    p_notify = subparsers.add_parser('notify', help='哲学的通知を即時発行')
    p_notify.add_argument('--desktop', action='store_true', help='デスクトップ通知も発行')
    p_notify.add_argument('--terminal', action='store_true', help='ターミナル通知も発行')

    p_random = subparsers.add_parser('random', help='ランダム間隔で哲学的通知を発行')
    p_random.add_argument('--interval', type=int, default=30, help='通知間隔(秒)')
    p_random.add_argument('--count', type=int, default=5, help='通知回数')
    p_random.add_argument('--desktop', action='store_true', help='デスクトップ通知も発行')
    p_random.add_argument('--terminal', action='store_true', help='ターミナル通知も発行')

    p_list = subparsers.add_parser('list', help='通知履歴を表示')
    p_summary = subparsers.add_parser('summary', help='通知履歴の要約')

    return parser.parse_args()


def main():
    args = parse_args()
    if args.command == 'notify':
        random_decree_action(desktop=args.desktop, terminal=args.terminal or not args.desktop)
    elif args.command == 'random':
        for _ in range(args.count):
            random_decree_action(desktop=args.desktop, terminal=args.terminal or not args.desktop)
            time.sleep(args.interval)
    elif args.command == 'list':
        list_history()
    elif args.command == 'summary':
        summary()
    else:
        print("未定義のコマンドです。")

if __name__ == '__main__':
    main()
