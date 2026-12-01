import sys
import argparse
import random
import time
import threading
import platform

try:
    from plyer import notification
    PLYER_AVAILABLE = True
except ImportError:
    PLYER_AVAILABLE = False

FAKE_TITLES = [
    "伝説のバグ退治師",
    "第7世代AIの名機",
    "OS公式サポート猫",
    "初代バージョン管理者",
    "謎の暗号解読者",
    "幻のUIデザイナー",
    "世界最速コンパイラ",
    "不滅のデバッグ仙人",
    "仮想空間の守護者",
    "永遠のコマンドライン詩人"
]

FAKE_NAMES = [
    "田中バグ蔵",
    "コーディンX",
    "バグミー",
    "ギットン卿",
    "ミスター・デコード",
    "エディット・ピクセル",
    "リブート博士",
    "クラッシュ・マスター",
    "コードン・ブルー",
    "シェル・スクリプトン"
]

FAKE_PHRASES = [
    "の誕生日です！",
    "の誕生日を祝福しましょう。",
    "の生誕祭です。",
    "の記念日をお祝いします。",
    "の誕生日です。",
    "の生誕記念日です。"
]

HISTORY = []

DEFAULT_MIN_INTERVAL = 900  # 15分
DEFAULT_MAX_INTERVAL = 2700 # 45分


def generate_fake_celebrity():
    title = random.choice(FAKE_TITLES)
    name = random.choice(FAKE_NAMES)
    phrase = random.choice(FAKE_PHRASES)
    return f"{title}・{name}{phrase}"

def show_notification(message):
    if PLYER_AVAILABLE:
        try:
            notification.notify(
                title="[通知] 本日",
                message=message,
                app_name="FakeCelebrityBirthdayNotifier",
                timeout=8
            )
        except Exception:
            print(f"[通知] {message}")
    else:
        print(f"[通知] {message}")

def notify_once():
    msg = generate_fake_celebrity()
    HISTORY.append(msg)
    show_notification(msg)

def run_random_notifier(min_interval, max_interval, stop_event):
    while not stop_event.is_set():
        interval = random.randint(min_interval, max_interval)
        time.sleep(interval)
        notify_once()

def list_history():
    if not HISTORY:
        print("まだ通知履歴はありません。")
        return
    print("== 通知履歴 ==")
    for i, msg in enumerate(HISTORY, 1):
        print(f"{i}: {msg}")

def summary():
    print(f"これまでに{len(HISTORY)}件の架空有名人誕生日を通知しました。")
    if HISTORY:
        print(f"最新: {HISTORY[-1]}")

def main():
    parser = argparse.ArgumentParser(description="謎の有名人の誕生日をランダムに通知するスキル")
    subparsers = parser.add_subparsers(dest="command")

    parser_run = subparsers.add_parser("run", help="ランダム通知モードで起動")
    parser_run.add_argument("--min-interval", type=int, default=DEFAULT_MIN_INTERVAL, help="通知の最小間隔(秒)")
    parser_run.add_argument("--max-interval", type=int, default=DEFAULT_MAX_INTERVAL, help="通知の最大間隔(秒)")

    parser_once = subparsers.add_parser("once", help="1回だけ通知")
    parser_list = subparsers.add_parser("list", help="通知履歴を表示")
    parser_summary = subparsers.add_parser("summary", help="通知サマリーを表示")

    args = parser.parse_args()

    if args.command == "run":
        stop_event = threading.Event()
        print("[起動] 架空有名人誕生日通知スキルが開始されました。Ctrl+Cで停止します。")
        try:
            while True:
                notify_once()
                interval = random.randint(args.min_interval, args.max_interval)
                time.sleep(interval)
        except KeyboardInterrupt:
            print("\n[終了] 通知スキルを停止しました。")
    elif args.command == "once":
        notify_once()
    elif args.command == "list":
        list_history()
    elif args.command == "summary":
        summary()
    else:
        parser.print_help()

if __name__ == '__main__':
    main()
