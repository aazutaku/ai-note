import argparse
import random
import sys
import time
import platform
import subprocess
from typing import List

QUANTUM_ALERTS = [
    "あなたの作業状態が同時に存在／未存在です。",
    "観測者が増えるとバグも増えます。",
    "シュレディンガーのバグが発生しました。修正は観測後に確定します。",
    "量子デバッグが失敗しました。不確定性が上昇しています。",
    "この警告は同時に発生し、発生していません。",
    "バグは観測されるまで存在しません。",
    "OSの波動関数が崩壊しました。再起動を観測してください。",
    "あなたのプロセスIDは不確定です。",
    "量子重ね合わせ中にエラーが発生しました。",
    "デバッグ結果は観測するまで確定しません。",
    "バグの位置は測定できませんが、速度は不明です。",
    "観測することで現実が書き換わります。",
    "量子もつれたバグが検出されました。",
    "このアラートは同時に真であり偽です。",
    "OSのエントロピーが増大しています。",
    "未観測のエラーが存在する可能性があります。",
    "パッチは同時に適用／未適用です。",
    "観測者がいないとき、ログは存在しません。",
    "バグの存在確率が50%を超えました。",
    "量子状態のまま作業を続行します。"
]

TERMINAL_PREFIX = "[Quantum Enigma Alert]"


def select_random_alert() -> str:
    return random.choice(QUANTUM_ALERTS)


def show_terminal_alert(alert: str):
    print(f"{TERMINAL_PREFIX}\n{alert}\n")


def show_desktop_notification(alert: str):
    system = platform.system()
    title = "Quantum Enigma Alert"
    if system == "Darwin":
        # macOS: use osascript
        script = f'display notification "{alert}" with title "{title}"'
        subprocess.run(["osascript", "-e", script], check=False)
    elif system == "Linux":
        # Linux: use notify-send
        subprocess.run(["notify-send", title, alert], check=False)
    elif system == "Windows":
        # Windows: use powershell toast notification
        ps_script = f"[Windows.UI.Notifications.ToastNotificationManager, Windows.UI.Notifications, ContentType = WindowsRuntime] > $null; " \
                   f"$template = [Windows.UI.Notifications.ToastNotificationManager]::GetTemplateContent([Windows.UI.Notifications.ToastTemplateType]::ToastText02); " \
                   f"$template.GetElementsByTagName('text')[0].AppendChild($template.CreateTextNode('{title}')) > $null; " \
                   f"$template.GetElementsByTagName('text')[1].AppendChild($template.CreateTextNode('{alert}')) > $null; " \
                   f"$toast = [Windows.UI.Notifications.ToastNotification]::new($template); " \
                   f"$notifier = [Windows.UI.Notifications.ToastNotificationManager]::CreateToastNotifier('QuantumEnigma'); " \
                   f"$notifier.Show($toast);"
        subprocess.run(["powershell", "-Command", ps_script], check=False)
    else:
        # fallback: terminal
        show_terminal_alert(alert)


def list_alerts():
    print("利用可能な量子エニグマ警告一覧:")
    for i, alert in enumerate(QUANTUM_ALERTS, 1):
        print(f"{i}. {alert}")


def summary():
    print("Quantum Enigma Alert Skill概要:")
    print(f"登録済み警告数: {len(QUANTUM_ALERTS)}")
    print("このスクリプトは、意味不明な量子OS風アラートをランダムに発生させます。")
    print("通知はターミナルまたはOSのデスクトップ通知機能を利用します。")


def main():
    parser = argparse.ArgumentParser(description="Quantum Enigma Alert Skill")
    subparsers = parser.add_subparsers(dest="command", required=True)

    # log: 発動 (アラート表示)
    log_parser = subparsers.add_parser("log", help="ランダムな量子エニグマ警告を表示")
    log_parser.add_argument("--desktop", action="store_true", help="デスクトップ通知も併用する")
    log_parser.add_argument("--count", type=int, default=1, help="連続発動回数")
    log_parser.add_argument("--interval", type=float, default=0.0, help="連続発動時の間隔(秒)")

    # list: 一覧
    list_parser = subparsers.add_parser("list", help="全警告メッセージ一覧を表示")

    # summary: 概要
    summary_parser = subparsers.add_parser("summary", help="Skill概要を表示")

    args = parser.parse_args()

    if args.command == "log":
        for i in range(args.count):
            alert = select_random_alert()
            show_terminal_alert(alert)
            if args.desktop:
                show_desktop_notification(alert)
            if i < args.count - 1 and args.interval > 0:
                time.sleep(args.interval)
    elif args.command == "list":
        list_alerts()
    elif args.command == "summary":
        summary()
    else:
        parser.print_help()
        sys.exit(1)

if __name__ == '__main__':
    main()
