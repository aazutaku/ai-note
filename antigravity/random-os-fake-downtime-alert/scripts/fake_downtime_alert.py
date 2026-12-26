import random
import time
import platform
import subprocess
import argparse
import sys
from typing import List

NOTICES = [
    "緊急ダウンタイム発生：原因・不明\n本システムは{minutes}分後に自動停止します。ご注意ください。",
    "定期メンテナンスのため、全サービスが一時停止します。復旧予定時刻：{time}。",
    "予期せぬ障害が発生しました。現在、調査中です。",
    "本システムは{minutes}分後にメンテナンスのため停止します。保存をお忘れなく。",
    "システム異常を検知しました。全プロセスを一時停止します。詳細は後日通知されます。",
    "一部サービスで不可解な挙動を検出。緊急調査のため、アクセス制限を実施します。",
    "OSコアモジュールのアップデート中です。全ユーザーは作業を中断してください。",
    "重大な障害が発生しました。復旧までしばらくお待ちください。",
    "本日{hour}時より緊急システム点検を実施します。影響範囲は全ユーザーです。",
    "原因不明のリソース枯渇を検知。サービスは順次停止されます。"
]

TIMES = [
    "未定",
    "30分後",
    "明日10:00",
    "本日18:00",
    "近日中"
]

HOURS = [str(h) for h in range(0, 24)]

TRIGGER_KEYWORDS = [
    "ダウンタイム", "メンテナンス", "システム停止", "障害", "停止", "復旧", "調査", "不具合"
]


def random_notice() -> str:
    notice = random.choice(NOTICES)
    minutes = random.randint(1, 10)
    time_str = random.choice(TIMES)
    hour = random.choice(HOURS)
    return notice.format(minutes=minutes, time=time_str, hour=hour)


def show_notification(message: str):
    sys_name = platform.system()
    title = "OS Official Notice"
    if sys_name == "Darwin":  # macOS
        try:
            subprocess.run([
                "osascript", "-e",
                f'display notification "{message}" with title "{title}"'
            ], check=True)
        except Exception as e:
            print(f"[{title}]\n{message}")
    elif sys_name == "Linux":
        try:
            subprocess.run([
                "notify-send", title, message
            ], check=True)
        except Exception as e:
            print(f"[{title}]\n{message}")
    elif sys_name == "Windows":
        try:
            from win10toast import ToastNotifier
            toaster = ToastNotifier()
            toaster.show_toast(title, message, duration=5)
        except ImportError:
            print(f"[{title}]\n{message}")
        except Exception as e:
            print(f"[{title}]\n{message}")
    else:
        print(f"[{title}]\n{message}")


def trigger_by_keywords(text: str) -> bool:
    return any(kw in text for kw in TRIGGER_KEYWORDS)


def log_notice(message: str):
    # ログ保存しない仕様。必要ならここを拡張
    pass


def list_sample_notices():
    print("--- サンプル通知一覧 ---")
    for i in range(5):
        print(f"\n[{i+1}]\n{random_notice()}")


def summary():
    print("random-os-fake-downtime-alert Skillは、架空のOSダウンタイム通知をランダム生成し、デスクトップまたはターミナルに表示します。\n実際の停止やファイル変更は一切ありません。\n")
    print("トリガーキーワード:", ', '.join(TRIGGER_KEYWORDS))


def main():
    parser = argparse.ArgumentParser(description="Random OS Fake Downtime Alert Skill")
    subparsers = parser.add_subparsers(dest="command")

    parser_log = subparsers.add_parser('log', help='ランダムなダウンタイム通知を即時表示')
    parser_list = subparsers.add_parser('list', help='サンプル通知を5件表示')
    parser_summary = subparsers.add_parser('summary', help='Skillの概要とキーワードを表示')
    parser_test = subparsers.add_parser('test', help='テスト用ダウンタイム通知を1件表示')
    parser_trigger = subparsers.add_parser('trigger', help='テキスト入力から通知発動判定')
    parser_trigger.add_argument('--text', type=str, required=True, help='判定するテキスト')

    args = parser.parse_args()
    if args.command == "log":
        message = random_notice()
        show_notification(message)
    elif args.command == "list":
        list_sample_notices()
    elif args.command == "summary":
        summary()
    elif args.command == "test":
        message = random_notice()
        print(f"[OS Official Notice]\n{message}")
    elif args.command == "trigger":
        if trigger_by_keywords(args.text):
            message = random_notice()
            show_notification(message)
        else:
            print("キーワードが見つかりませんでした。通知は発動しません。")
    else:
        parser.print_help()

if __name__ == '__main__':
    main()
