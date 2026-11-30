import sys
import random
import argparse
import platform
import subprocess
import time
from typing import List

QUANTUM_MESSAGES = [
    "あなたの作業状態は同時に存在／未存在です。",
    "観測者が増えるとバグも増えます。",
    "このプロセスは観測されるまで未定義です。",
    "シュレディンガーのバグが発生しました。開くまで結果は不明です。",
    "あなたのファイルは保存されているかもしれませんし、されていないかもしれません。",
    "量子デバッグモードが有効です。バグは観測されるまで存在しません。",
    "OSがあなたを観測しています。観測をやめるとプロセスも消えます。",
    "この警告は同時に重大であり、無意味でもあります。",
    "あなたのコマンドは成功しつつ失敗しています。",
    "量子もつれによる依存関係エラーが発生しました。",
    "観測しなければバグは存在しません。",
    "エラー状態は観測者依存です。",
    "あなたのプロセスIDは重ね合わせ状態です。",
    "この通知は既に読まれているかもしれません。",
    "量子状態のため、進捗は確率的です。",
    "観測がなければログも存在しません。",
    "バグ修正は観測後に確定します。",
    "OSの波動関数が崩壊しました。",
    "あなたの作業はパラレルワールドでのみ成功しています。",
    "この警告は同時に意味があり、意味がありません。"
]

NOTIFY_TITLE = "OS公式量子エニグマ警告"


def select_random_message() -> str:
    return random.choice(QUANTUM_MESSAGES)


def show_terminal_alert(message: str):
    border = "[{}]".format(NOTIFY_TITLE)
    print(f"{border}\n{message}\n")


def show_desktop_notification(message: str):
    system = platform.system()
    try:
        if system == "Linux":
            subprocess.run([
                "notify-send", NOTIFY_TITLE, message
            ], check=True)
        elif system == "Darwin":
            # macOS notification via AppleScript
            script = f'display notification "{message}" with title "{NOTIFY_TITLE}"'
            subprocess.run([
                "osascript", "-e", script
            ], check=True)
        elif system == "Windows":
            try:
                from win10toast import ToastNotifier
                toaster = ToastNotifier()
                toaster.show_toast(NOTIFY_TITLE, message, duration=5)
            except ImportError:
                show_terminal_alert("win10toastが未インストールのため、ターミナル通知のみ行います。\n" + message)
        else:
            show_terminal_alert(message)
    except Exception as e:
        show_terminal_alert(f"デスクトップ通知失敗: {e}\n{message}")


def alert(mode: str = "auto", count: int = 1, interval: float = 0.0, desktop: bool = False):
    for _ in range(count):
        msg = select_random_message()
        if desktop:
            show_desktop_notification(msg)
        show_terminal_alert(msg)
        if interval > 0.0:
            time.sleep(interval)


def list_messages():
    print("=== 量子エニグマ警告メッセージ一覧 ===")
    for i, m in enumerate(QUANTUM_MESSAGES, 1):
        print(f"{i:2d}. {m}")


def summary():
    print(f"このSkillは{len(QUANTUM_MESSAGES)}種類の量子ジョーク通知をランダム生成します。\n" \
          "デスクトップ通知とターミナル出力の両方に対応しています。\n" \
          "実用性はありませんが、不可解な混乱と笑いを提供します。\n")


def parse_args():
    parser = argparse.ArgumentParser(
        description="量子エニグマ警告スキル: 意味不明な量子ジョーク通知をランダム生成します。"
    )
    subparsers = parser.add_subparsers(dest="command", required=False)

    alert_parser = subparsers.add_parser("alert", help="警告をランダム表示 (デフォルト)")
    alert_parser.add_argument("-n", "--count", type=int, default=1, help="通知回数")
    alert_parser.add_argument("-i", "--interval", type=float, default=0.0, help="通知間隔(秒)")
    alert_parser.add_argument("--desktop", action="store_true", help="デスクトップ通知も行う")

    list_parser = subparsers.add_parser("list", help="全メッセージ一覧を表示")
    summary_parser = subparsers.add_parser("summary", help="Skill概要を表示")

    parser.add_argument("--desktop", action="store_true", help="デスクトップ通知も行う (グローバル)")
    parser.add_argument("-n", "--count", type=int, default=1, help="通知回数 (グローバル)")
    parser.add_argument("-i", "--interval", type=float, default=0.0, help="通知間隔(秒) (グローバル)")

    return parser.parse_args()


def main():
    args = parse_args()
    command = args.command or "alert"
    if command == "alert":
        count = getattr(args, "count", 1)
        interval = getattr(args, "interval", 0.0)
        desktop = getattr(args, "desktop", False)
        alert(count=count, interval=interval, desktop=desktop)
    elif command == "list":
        list_messages()
    elif command == "summary":
        summary()
    else:
        alert(count=1, desktop=False)

if __name__ == '__main__':
    main()
