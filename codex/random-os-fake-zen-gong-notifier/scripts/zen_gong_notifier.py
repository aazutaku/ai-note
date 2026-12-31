import sys
import random
import time
import argparse
import platform
import subprocess
from threading import Thread, Event

ZEN_MESSAGES = [
    "今こそ一息、無の境地へ。",
    "思考の波を静めよ。",
    "バグを手放しなさい。",
    "静寂の中に答えがある。",
    "あなたは今、ここにいる。",
    "コードにも休息を。",
    "焦りを手放し、呼吸を整えよ。",
    "エラーもまた道である。",
    "一行ごとに悟りを。",
    "バグは幻影、心は静かに。",
    "何もしないことも選択肢。",
    "禅の鐘が鳴り響く。",
    "今を感じて。",
    "保存はこまめに。",
    "無心でコンパイルせよ。"
]

NOTIFIER_TITLE = "OS Zen Gong"


def send_notification(message):
    system = platform.system()
    if system == "Darwin":
        # macOS: use osascript
        try:
            subprocess.run([
                "osascript", "-e",
                f'display notification "{message}" with title "{NOTIFIER_TITLE}"'
            ], check=True)
        except Exception:
            print(f"[{NOTIFIER_TITLE}] {message}")
    elif system == "Linux":
        # Linux: use notify-send
        try:
            subprocess.run([
                "notify-send", NOTIFIER_TITLE, message], check=True)
        except Exception:
            print(f"[{NOTIFIER_TITLE}] {message}")
    elif system == "Windows":
        # Windows: use Toast notification via powershell
        try:
            script = (
                f'[Windows.UI.Notifications.ToastNotificationManager, Windows.UI.Notifications, ContentType = WindowsRuntime] > $null;'
                f'$template = [Windows.UI.Notifications.ToastNotificationManager]::GetTemplateContent([Windows.UI.Notifications.ToastTemplateType]::ToastText02);'
                f'$toastXml = $template;'
                f'$stringElements = $toastXml.GetElementsByTagName("text");'
                f'$stringElements[0].AppendChild($toastXml.CreateTextNode("{NOTIFIER_TITLE}")) > $null;'
                f'$stringElements[1].AppendChild($toastXml.CreateTextNode("{message}")) > $null;'
                f'$toast = [Windows.UI.Notifications.ToastNotification]::new($toastXml);'
                f'$notifier = [Windows.UI.Notifications.ToastNotificationManager]::CreateToastNotifier("ZenGong");'
                f'$notifier.Show($toast);'
            )
            subprocess.run(["powershell", "-Command", script], check=True)
        except Exception:
            print(f"[{NOTIFIER_TITLE}] {message}")
    else:
        # Fallback: terminal output
        print(f"[{NOTIFIER_TITLE}] {message}")


def random_zen_message():
    return random.choice(ZEN_MESSAGES)


def notify_once():
    message = random_zen_message()
    send_notification(message)


def notify_loop(interval=600, stop_event=None):
    while not (stop_event and stop_event.is_set()):
        notify_once()
        for _ in range(interval):
            if stop_event and stop_event.is_set():
                break
            time.sleep(1)


def list_messages():
    print("--- 登録済みZenメッセージ一覧 ---")
    for i, msg in enumerate(ZEN_MESSAGES, 1):
        print(f"{i:2d}. {msg}")


def add_message(new_msg):
    if new_msg in ZEN_MESSAGES:
        print("既に登録されています。")
    else:
        ZEN_MESSAGES.append(new_msg)
        print(f"追加しました: {new_msg}")


def main():
    parser = argparse.ArgumentParser(description="OS Zen Gong Notifier")
    subparsers = parser.add_subparsers(dest="command", help="サブコマンド")

    parser_once = subparsers.add_parser("once", help="1回だけ禅の鐘を鳴らす")
    parser_loop = subparsers.add_parser("loop", help="定期的に禅の鐘を鳴らす")
    parser_loop.add_argument("-i", "--interval", type=int, default=600, help="通知間隔(秒)")
    parser_list = subparsers.add_parser("list", help="メッセージ一覧表示")
    parser_add = subparsers.add_parser("add", help="新しいメッセージを追加")
    parser_add.add_argument("message", type=str, help="追加する禅メッセージ")

    args = parser.parse_args()

    if args.command == "once":
        notify_once()
    elif args.command == "loop":
        stop_event = Event()
        try:
            notify_loop(args.interval, stop_event)
        except KeyboardInterrupt:
            print("\n[Zen Gong] 停止します。")
            stop_event.set()
    elif args.command == "list":
        list_messages()
    elif args.command == "add":
        add_message(args.message)
    else:
        parser.print_help()

if __name__ == '__main__':
    main()
