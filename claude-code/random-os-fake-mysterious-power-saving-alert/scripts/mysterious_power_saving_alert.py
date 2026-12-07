import random
import time
import sys
import argparse
import os
try:
    from plyer import notification
    PLYER_AVAILABLE = True
except ImportError:
    PLYER_AVAILABLE = False

ALERT_MESSAGES = [
    "深夜モード：あなたのPCは月光波を受信中。全プロセスが夢見心地になります。",
    "CPUが怠ける準備を開始しました。しばらくお待ちください。",
    "あなたの指が一定時間動かないため、強制休眠まで残り10分です。",
    "メモリが自主的に省エネモードへ。思い出も一時退避中。",
    "バッテリーが自己主張モードに入りました。しばらく放置してください。",
    "OSが無意味な省エネアクションを検討中です。",
    "ディスプレイが夢を見る準備を始めました。",
    "USBポートが自主的に冬眠を開始しました。",
    "ファンが自分探しの旅に出ました。",
    "あなたのマウスが省エネのために右クリックを封印します。",
    "仮想メモリが現実逃避モードに切り替わります。",
    "省エネ警告：今こそ深呼吸してください。",
    "CPUコアが順番に昼寝を始めます。",
    "あなたのキーボードが静音モードに切り替わりました（実感はありません）。",
    "ネットワークが省エネのためにランダムで切断されるかもしれません。",
    "OSが謎の省エネアルゴリズムを適用中です。",
    "バッテリー残量が十分でも、念のため警告します。",
    "あなたのPCが“無駄な省エネ”フェーズに突入しました。",
    "今から全ウィンドウがうっすら眠そうになります。",
    "省エネ警告：目を閉じて5秒間待ってください。"
]

LOG_FILE = os.path.expanduser("~/.mysterious_power_saving_alert.log")


def log_alert(message):
    timestamp = time.strftime("%Y-%m-%d %H:%M:%S")
    with open(LOG_FILE, "a", encoding="utf-8") as f:
        f.write(f"[{timestamp}] {message}\n")


def show_terminal_alert(message):
    now = time.strftime("%H:%M:%S")
    print(f"[OS省エネ警告] {now}\n{message}\n")


def show_desktop_notification(message):
    if not PLYER_AVAILABLE:
        return False
    try:
        notification.notify(
            title="OS省エネ警告",
            message=message,
            timeout=10
        )
        return True
    except Exception:
        return False


def random_alert():
    message = random.choice(ALERT_MESSAGES)
    show_terminal_alert(message)
    show_desktop_notification(message)
    log_alert(message)
    return message


def list_alerts():
    print("== 収録されている省エネ警告メッセージ一覧 ==")
    for i, msg in enumerate(ALERT_MESSAGES, 1):
        print(f"{i:02d}. {msg}")


def show_log():
    if not os.path.exists(LOG_FILE):
        print("ログファイルはまだありません。")
        return
    print(f"== ログファイル: {LOG_FILE} ==")
    with open(LOG_FILE, "r", encoding="utf-8") as f:
        for line in f:
            print(line.strip())


def summary():
    if not os.path.exists(LOG_FILE):
        print("ログファイルはまだありません。")
        return
    counts = {}
    with open(LOG_FILE, "r", encoding="utf-8") as f:
        for line in f:
            for msg in ALERT_MESSAGES:
                if msg in line:
                    counts[msg] = counts.get(msg, 0) + 1
    print("== 警告メッセージ使用回数サマリー ==")
    for msg, cnt in sorted(counts.items(), key=lambda x: -x[1]):
        print(f"{cnt:3d}回: {msg}")


def parse_args():
    parser = argparse.ArgumentParser(description="謎のOS公式・不可解な省エネ警告をランダム表示するスクリプト")
    subparsers = parser.add_subparsers(dest="command", required=True)

    subparsers.add_parser("alert", help="ランダム警告を1件表示")
    subparsers.add_parser("list", help="全警告メッセージ一覧を表示")
    subparsers.add_parser("log", help="過去の警告ログを表示")
    subparsers.add_parser("summary", help="警告メッセージの使用回数サマリー")
    return parser.parse_args()


def main():
    args = parse_args()
    if args.command == "alert":
        random_alert()
    elif args.command == "list":
        list_alerts()
    elif args.command == "log":
        show_log()
    elif args.command == "summary":
        summary()
    else:
        print("不明なコマンドです。--help を参照してください。")

if __name__ == "__main__":
    main()
