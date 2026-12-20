import sys
import random
import argparse
import platform
import subprocess
from typing import List

try:
    from plyer import notification
    PLYER_AVAILABLE = True
except ImportError:
    PLYER_AVAILABLE = False

ALERT_MESSAGES = [
    "本日、コーヒー豆の精霊があなたを見守っています。",
    "OSの神託: 今日のキーボードはややツンデレ。",
    "システム時計の針が、あなたの幸運を指しています。",
    "ファイルシステムの精霊が、今日も静かに応援中。",
    "今日のターミナルには謎の加護が宿っています。",
    "OSの裏側で、謎の妖精が踊っています。",
    "あなたのパスワードは今日も秘密です。",
    "バックスペースの神様が、誤字脱字を防いでくれるでしょう。",
    "今日のプロセスIDには幸運が宿っています。",
    "メモリの妖精が、あなたの作業効率をそっと底上げ。",
    "ビープ音が鳴ったら、何か良いことが起こるかも。",
    "今日のOSカーネルはちょっとご機嫌。",
    "謎のバイナリがあなたを見守っています。",
    "今日のログファイルには秘密のメッセージが隠れているかも。",
    "シェルの精霊が、あなたのコマンドを応援中。",
    "デスクトップの壁紙が、あなたの運勢を左右します。",
    "今日のタスクスケジューラは気まぐれです。",
    "ネットワークの神様が、通信速度をそっと見守ります。",
    "USBポートに幸運の風が吹いています。",
    "今日のCapsLockキーは封印されています。"
]

TITLE = "OS公式モーニングアラート"


def pick_random_message() -> str:
    return random.choice(ALERT_MESSAGES)


def show_terminal_alert(message: str):
    print(f"[{TITLE}]\n{message}\n")


def show_desktop_notification(message: str):
    system = platform.system()
    if PLYER_AVAILABLE:
        try:
            notification.notify(
                title=TITLE,
                message=message,
                timeout=6
            )
            return
        except Exception:
            pass
    # Fallbacks
    if system == "Darwin":  # macOS
        try:
            subprocess.run([
                "osascript", "-e",
                f'display notification "{message}" with title "{TITLE}"'
            ], check=True)
        except Exception:
            show_terminal_alert(message)
    elif system == "Linux":
        try:
            subprocess.run([
                "notify-send", TITLE, message], check=True)
        except Exception:
            show_terminal_alert(message)
    elif system == "Windows":
        try:
            import win10toast
            toaster = win10toast.ToastNotifier()
            toaster.show_toast(TITLE, message, duration=6)
        except Exception:
            show_terminal_alert(message)
    else:
        show_terminal_alert(message)


def list_messages():
    print("\n== モーニングアラート・メッセージ一覧 ==\n")
    for idx, msg in enumerate(ALERT_MESSAGES, 1):
        print(f"{idx:2d}. {msg}")
    print("\n全てランダムで表示されます。\n")


def summary():
    print(f"\nこのSkillは{len(ALERT_MESSAGES)}種類の摩訶不思議なアラートを収録しています。\n")
    print("実データや環境への影響は一切ありません。\n")


def main():
    parser = argparse.ArgumentParser(
        description="謎のOS公式・摩訶不思議なモーニングアラート通知を表示します。"
    )
    subparsers = parser.add_subparsers(dest="command", help="サブコマンド")

    parser_alert = subparsers.add_parser("alert", help="ランダムなモーニングアラートを表示")
    parser_alert.add_argument(
        "--terminal", action="store_true", help="必ずターミナル出力にする"
    )
    parser_alert.add_argument(
        "--desktop", action="store_true", help="必ずデスクトップ通知にする"
    )

    parser_list = subparsers.add_parser("list", help="全メッセージを一覧表示")
    parser_summary = subparsers.add_parser("summary", help="Skillの概要を表示")

    args = parser.parse_args()

    if args.command == "alert":
        msg = pick_random_message()
        if args.terminal:
            show_terminal_alert(msg)
        elif args.desktop:
            show_desktop_notification(msg)
        else:
            # デスクトップ通知可能ならそちら、失敗時はターミナル
            try:
                show_desktop_notification(msg)
            except Exception:
                show_terminal_alert(msg)
    elif args.command == "list":
        list_messages()
    elif args.command == "summary":
        summary()
    else:
        parser.print_help()

if __name__ == '__main__':
    main()
