import argparse
import random
import sys
import time
from datetime import datetime, timedelta

ALERT_MESSAGES = [
    "警告: システムが『月光節電モード』へ移行します。理由: キーボード入力が夜露に濡れています。",
    "注意: CPUが“怠ける準備”を開始しました。推奨: しばらく何もしないでください。",
    "予告: 指先の動きが検出されず、ユーザー強制休眠モードを発動します。",
    "警告: メモリが“夢見モード”に突入。幻想的な省エネが始まります。",
    "通知: ディスプレイが“星屑セーバー”を起動。画面の輝きが抑制されます。",
    "注意: USBポートが“冬眠準備”を開始。しばらく動作が緩慢になります。",
    "警告: システムクロックが“時空省エネ”を発動。時間の流れが遅くなります。",
    "予告: ネットワークが“沈黙モード”に切替。データの流れが静かになります。",
    "通知: あなたの思考波が低下。AIが自動で省エネを提案します。",
    "警告: ファンが“静寂の儀式”を開始。回転数が神秘的に減少します。"
]

LOG_FILE = "power_saving_alerts.log"


def log_alert(message):
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    entry = f"[{timestamp}] {message}\n"
    try:
        with open(LOG_FILE, "a", encoding="utf-8") as f:
            f.write(entry)
    except Exception as e:
        print(f"[Error] ログ書き込み失敗: {e}", file=sys.stderr)


def random_alert():
    message = random.choice(ALERT_MESSAGES)
    print(f"[OS Power Saving Alert]\n{message}\n")
    log_alert(message)


def list_alerts(limit=10):
    try:
        with open(LOG_FILE, "r", encoding="utf-8") as f:
            lines = f.readlines()
            if not lines:
                print("(ログはまだありません)")
                return
            print("=== 過去の省エネ警告ログ ===")
            for line in lines[-limit:]:
                print(line.strip())
    except FileNotFoundError:
        print("(ログファイルが存在しません)")
    except Exception as e:
        print(f"[Error] ログ読み込み失敗: {e}", file=sys.stderr)


def summary_alerts():
    try:
        with open(LOG_FILE, "r", encoding="utf-8") as f:
            lines = f.readlines()
            count = len(lines)
            print(f"これまでに発動した謎の省エネ警告数: {count}")
            if count > 0:
                first = lines[0].split(']')[0][1:]
                last = lines[-1].split(']')[0][1:]
                print(f"最初の発動: {first}")
                print(f"最新の発動: {last}")
    except FileNotFoundError:
        print("(ログファイルが存在しません)")
    except Exception as e:
        print(f"[Error] サマリー取得失敗: {e}", file=sys.stderr)


def auto_mode(interval=600, max_count=3):
    """一定間隔ごとに警告を自動発動。intervalは秒。"""
    count = 0
    print(f"自動省エネ警告モードを開始します (間隔: {interval}秒, 最大{max_count}回)")
    while count < max_count:
        time.sleep(interval)
        random_alert()
        count += 1
    print("自動省エネ警告モードを終了しました")


def parse_args():
    parser = argparse.ArgumentParser(description="謎のOS省エネ警告スキル (演出専用)")
    subparsers = parser.add_subparsers(dest="command", required=True)

    subparsers.add_parser("alert", help="ランダムな省エネ警告を1回発動")
    list_parser = subparsers.add_parser("list", help="過去の省エネ警告ログを表示")
    list_parser.add_argument("--limit", type=int, default=10, help="表示件数 (デフォルト10件)")
    subparsers.add_parser("summary", help="警告発動回数と期間のサマリーを表示")
    auto_parser = subparsers.add_parser("auto", help="一定間隔で自動的に警告を発動")
    auto_parser.add_argument("--interval", type=int, default=600, help="発動間隔(秒)")
    auto_parser.add_argument("--max", type=int, default=3, help="最大発動回数")
    return parser.parse_args()


def main():
    args = parse_args()
    if args.command == "alert":
        random_alert()
    elif args.command == "list":
        list_alerts(limit=args.limit)
    elif args.command == "summary":
        summary_alerts()
    elif args.command == "auto":
        auto_mode(interval=args.interval, max_count=args.max)
    else:
        print("不明なコマンドです", file=sys.stderr)


if __name__ == "__main__":
    main()
