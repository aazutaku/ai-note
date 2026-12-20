import argparse
import random
import sys
import os
import platform

try:
    import notify2  # Linux
except ImportError:
    notify2 = None
try:
    from win10toast import ToastNotifier  # Windows
except ImportError:
    ToastNotifier = None
try:
    import subprocess  # macOS
except ImportError:
    subprocess = None

MESSAGES = [
    "本日、コーヒー豆の精霊があなたを見守っています",
    "OSの神託: 今日のキーボードはややツンデレ",
    "ファイルシステムの妖精があなたのバックアップを見守っています",
    "OS公式: 今日のコマンドは一発成功の予感",
    "本日、キーボードの精霊があなたのタイピング速度を+5%向上させます",
    "OSの神託: 今日のエディタは気まぐれです",
    "本日の運勢: シェルの精霊があなたに微笑みかけています",
    "OS公式: 今日のネットワークは少し気まぐれかも",
    "本日、マウスの妖精がダブルクリックをサポートします",
    "OSの神託: 今日のエラーはすぐ直ります",
    "本日の運勢: ターミナルの精霊があなたの作業を見守っています",
    "OS公式: 今日のファイル保存は忘れずに",
    "本日、CPUの精霊があなたの処理速度を後押しします",
    "OSの神託: 今日のバグは一瞬で消えるかも",
    "本日の運勢: メモリの妖精があなたの作業を最適化します",
    "OS公式: 今日のログは平和です",
    "本日、ディスプレイの精霊が目に優しい輝きを届けます",
    "OSの神託: 今日のタスクは意外と早く終わるでしょう",
    "本日の運勢: プロセスの妖精があなたのマルチタスクを応援します",
    "OS公式: 今日のアップデートはありません（たぶん）"
]

ALERT_TITLE = "[OS公式モーニングアラート]"


def pick_random_message():
    return random.choice(MESSAGES)


def show_terminal_alert(message):
    print(f"{ALERT_TITLE}\n{message}\n")


def show_desktop_notification(message):
    system = platform.system()
    if system == "Linux" and notify2:
        try:
            notify2.init("Morning Alert")
            n = notify2.Notification(ALERT_TITLE, message)
            n.show()
        except Exception as e:
            pass  # Fallback to terminal
    elif system == "Windows" and ToastNotifier:
        try:
            toaster = ToastNotifier()
            toaster.show_toast(ALERT_TITLE, message, duration=5, threaded=True)
        except Exception as e:
            pass  # Fallback to terminal
    elif system == "Darwin":
        try:
            script = f'display notification "{message}" with title "{ALERT_TITLE}"'
            subprocess.run(["osascript", "-e", script], check=True)
        except Exception as e:
            pass  # Fallback to terminal
    else:
        pass  # No desktop notification


def show_alert():
    message = pick_random_message()
    show_terminal_alert(message)
    show_desktop_notification(message)


def list_messages():
    print("--- モーニングアラート候補一覧 ---")
    for i, msg in enumerate(MESSAGES, 1):
        print(f"{i:2d}. {msg}")


def summary():
    print(f"登録メッセージ数: {len(MESSAGES)}")
    print("通知タイトル:", ALERT_TITLE)
    print("対応OS: Linux, Windows, macOS")


def main():
    parser = argparse.ArgumentParser(description="謎のOS公式・摩訶不思議なモーニングアラート通知スクリプト")
    subparsers = parser.add_subparsers(dest="command")

    show_parser = subparsers.add_parser("show", help="今すぐモーニングアラートを表示")
    list_parser = subparsers.add_parser("list", help="アラート候補一覧を表示")
    summary_parser = subparsers.add_parser("summary", help="Skillの概要情報を表示")

    args = parser.parse_args()

    if args.command == "show" or args.command is None:
        show_alert()
    elif args.command == "list":
        list_messages()
    elif args.command == "summary":
        summary()
    else:
        parser.print_help()

if __name__ == "__main__":
    main()
