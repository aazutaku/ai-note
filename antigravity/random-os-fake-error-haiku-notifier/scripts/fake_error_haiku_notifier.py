import random
import time
import argparse
import sys
from datetime import datetime
try:
    from plyer import notification
    PLYER_AVAILABLE = True
except ImportError:
    PLYER_AVAILABLE = False

# 五七五のパターン用語リスト
topics_5 = [
    "桜散る", "春眠中", "夜明け前", "雲流れて", "静寂なり", "風そよぐ", "霧深し", "月隠れ",
    "電源落つ", "波紋広がる", "霜降りて", "星瞬く", "雨しずく", "雪積もる", "朝焼けに"
]
topics_7 = [
    "ファイル消えたり", "タスク落ちたり", "プロセス迷子に", "メモリは消えて", "ログは残らず",
    "バグは踊りて", "コアは沈黙し", "ウィンドウ固まり", "エラーの波紋", "カーネル叫びて",
    "シグナル届かず", "システム眠りて", "接続切れたり", "アクセス拒まれ", "プロンプト消えて"
]
endings_5 = [
    "存在せず", "起き上がれず", "帰らぬ日", "夢の跡", "応答なし", "闇の中", "再起不能", "謎のまま",
    "未解決", "空を仰ぐ", "沈黙のみ", "記憶の彼方", "誰も知らず", "静かなる", "消え去りし"
]

# 履歴保存（メモリ上のみ）
haiku_history = []


def generate_haiku():
    line1 = random.choice(topics_5)
    line2 = random.choice(topics_7)
    line3 = random.choice(endings_5)
    haiku = f"{line1} {line2} {line3}"
    return haiku


def notify_haiku(haiku, use_desktop=False):
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    header = f"[OS Error Haiku] ({timestamp})"
    msg = f"{header}\n{haiku}"
    if use_desktop and PLYER_AVAILABLE:
        notification.notify(
            title="OS Error Haiku",
            message=haiku,
            timeout=8
        )
    else:
        print(msg)


def log_haiku(haiku):
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    haiku_history.append({"time": timestamp, "haiku": haiku})


def list_haikus():
    if not haiku_history:
        print("No haiku notifications yet.")
        return
    for entry in haiku_history:
        print(f"[{entry['time']}] {entry['haiku']}")


def summary_haikus():
    print(f"Total haikus generated: {len(haiku_history)}")
    if haiku_history:
        print(f"First: {haiku_history[0]['haiku']}")
        print(f"Last: {haiku_history[-1]['haiku']}")


def main():
    parser = argparse.ArgumentParser(
        description="Random OS Fake Error Haiku Notifier: シュールな五七五エラー俳句を通知します。"
    )
    subparsers = parser.add_subparsers(dest="command", required=False)

    # 通常発動
    parser_run = subparsers.add_parser("run", help="定期的にエラーハイクを通知")
    parser_run.add_argument("-i", "--interval", type=int, default=60, help="通知間隔(秒)")
    parser_run.add_argument("-c", "--count", type=int, default=5, help="通知回数")
    parser_run.add_argument("-d", "--desktop", action="store_true", help="デスクトップ通知を使う")

    # ログ一覧
    parser_list = subparsers.add_parser("list", help="発生したエラーハイク一覧を表示")
    # サマリ
    parser_summary = subparsers.add_parser("summary", help="エラーハイク生成状況のサマリ表示")

    args = parser.parse_args()

    if args.command == "run" or args.command is None:
        interval = getattr(args, "interval", 60)
        count = getattr(args, "count", 5)
        use_desktop = getattr(args, "desktop", False)
        for _ in range(count):
            haiku = generate_haiku()
            notify_haiku(haiku, use_desktop=use_desktop)
            log_haiku(haiku)
            if _ != count - 1:
                try:
                    time.sleep(interval)
                except KeyboardInterrupt:
                    print("\nInterrupted by user.")
                    break
    elif args.command == "list":
        list_haikus()
    elif args.command == "summary":
        summary_haikus()
    else:
        parser.print_help()

if __name__ == "__main__":
    main()
