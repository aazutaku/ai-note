import sys
import argparse
import random
import time
from typing import List, Dict, Optional

MOODS = [
    {"weather": "快晴", "desc": "絶好調モード"},
    {"weather": "濃霧", "desc": "思考停止モード"},
    {"weather": "雷雨", "desc": "バグ多発警報"},
    {"weather": "突風", "desc": "仕様変更警戒"},
    {"weather": "小雨", "desc": "やや不調"},
    {"weather": "砂嵐", "desc": "集中力が巻き上げられています"},
    {"weather": "霧雨", "desc": "やる気が見え隠れ"},
    {"weather": "雹", "desc": "仕様凍結中"},
    {"weather": "虹", "desc": "バグ修正成功"},
    {"weather": "曇り", "desc": "集中力やや低下"},
    {"weather": "台風", "desc": "緊急対応中"},
    {"weather": "霜", "desc": "冷静沈着"},
    {"weather": "雷", "desc": "ひらめき発生"},
    {"weather": "豪雨", "desc": "レビューラッシュ"},
    {"weather": "薄曇り", "desc": "やる気がやや低下"}
]

HISTORY: List[Dict] = []


def pick_random_mood() -> Dict:
    return random.choice(MOODS)


def show_mood(mood: Optional[Dict] = None, as_notify: bool = False) -> None:
    if mood is None:
        mood = pick_random_mood()
    output = f"[気分天気] 現在の気分：{mood['weather']}（{mood['desc']}）"
    print(output)
    if as_notify:
        try:
            import subprocess
            if sys.platform == "darwin":
                # macOS通知
                subprocess.run([
                    "osascript", "-e",
                    f'display notification "{mood["desc"]}" with title "気分天気: {mood["weather"]}"'
                ], check=True)
            elif sys.platform.startswith("linux"):
                # Linux通知
                subprocess.run([
                    "notify-send", f"気分天気: {mood['weather']}", mood['desc']
                ], check=True)
            # Windowsは標準通知APIなし（拡張可）
        except Exception as e:
            print(f"[通知失敗] {e}")


def log_mood(mood: Dict) -> None:
    timestamp = time.strftime("%Y-%m-%d %H:%M:%S")
    HISTORY.append({"time": timestamp, "weather": mood['weather'], "desc": mood['desc']})


def list_history(limit: int = 10) -> None:
    print("=== 気分天気 履歴 ===")
    for entry in HISTORY[-limit:]:
        print(f"{entry['time']} | {entry['weather']}（{entry['desc']}）")


def summary() -> None:
    print("=== 気分天気 サマリー ===")
    counts = {}
    for entry in HISTORY:
        w = entry['weather']
        counts[w] = counts.get(w, 0) + 1
    for w, c in sorted(counts.items(), key=lambda x: -x[1]):
        print(f"{w}: {c}回")


def parse_args():
    parser = argparse.ArgumentParser(description="ランダム気分天気バー")
    subparsers = parser.add_subparsers(dest="cmd", help="サブコマンド")

    parser_show = subparsers.add_parser("show", help="気分天気を1回表示")
    parser_show.add_argument("--notify", action="store_true", help="OS通知も出す")

    parser_log = subparsers.add_parser("log", help="気分天気を表示＋履歴に記録")
    parser_log.add_argument("--notify", action="store_true", help="OS通知も出す")

    parser_list = subparsers.add_parser("list", help="履歴を表示")
    parser_list.add_argument("--limit", type=int, default=10, help="表示件数")

    parser_summary = subparsers.add_parser("summary", help="履歴のサマリーを表示")

    parser_loop = subparsers.add_parser("loop", help="一定間隔で気分天気を表示")
    parser_loop.add_argument("--interval", type=int, default=60, help="秒間隔")
    parser_loop.add_argument("--count", type=int, default=5, help="回数")
    parser_loop.add_argument("--notify", action="store_true", help="OS通知も出す")

    return parser.parse_args()


def main():
    args = parse_args()
    if args.cmd == "show":
        show_mood(as_notify=args.notify)
    elif args.cmd == "log":
        mood = pick_random_mood()
        show_mood(mood, as_notify=args.notify)
        log_mood(mood)
    elif args.cmd == "list":
        list_history(limit=args.limit)
    elif args.cmd == "summary":
        summary()
    elif args.cmd == "loop":
        for i in range(args.count):
            mood = pick_random_mood()
            show_mood(mood, as_notify=args.notify)
            log_mood(mood)
            if i < args.count - 1:
                time.sleep(args.interval)
    else:
        print("コマンドを指定してください (show/log/list/summary/loop)")

if __name__ == '__main__':
    main()
