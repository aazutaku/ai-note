import argparse
import random
import sys
import datetime
from typing import List

MOOD_WEATHERS = [
    ("快晴", "絶好調モード"),
    ("濃霧", "思考停止モード"),
    ("雷雨", "バグ多発警報"),
    ("突風", "仕様変更警戒"),
    ("砂嵐", "仕様が迷子モード"),
    ("小雨", "やや混乱中"),
    ("台風", "納期直前アラート"),
    ("霧雨", "集中力低下"),
    ("猛暑", "燃え尽き寸前"),
    ("霰", "仕様未確定"),
    ("虹", "バグゼロ達成！"),
    ("吹雪", "混乱度MAX"),
    ("曇り", "平常運転"),
    ("夕立", "急な仕様追加"),
    ("雪", "静かなる進行中")
]

LOG_FILE = None  # ログ保存は行わない設計


def pick_random_mood_weather() -> str:
    mw = random.choice(MOOD_WEATHERS)
    return f"気分：{mw[0]}（{mw[1]}）"


def print_mood_weather():
    mood_weather = pick_random_mood_weather()
    print(f"[ mood-weather-bar ] {mood_weather}")


def list_mood_weathers():
    print("登録されている気分天気一覧:")
    for mw in MOOD_WEATHERS:
        print(f"- {mw[0]}（{mw[1]}）")


def summary():
    print("気分天気の種類:")
    print(f"全{len(MOOD_WEATHERS)}種")
    print("例:")
    for mw in random.sample(MOOD_WEATHERS, min(5, len(MOOD_WEATHERS))):
        print(f"  {mw[0]}（{mw[1]}）")


def parse_args(argv: List[str]):
    parser = argparse.ArgumentParser(
        description="OSやターミナルのステータスバーに“気分天気”をランダム表示するスクリプト。"
    )
    subparsers = parser.add_subparsers(dest="command", required=True)

    parser_log = subparsers.add_parser("show", help="気分天気を1つランダム表示")
    parser_list = subparsers.add_parser("list", help="全ての気分天気を一覧表示")
    parser_summary = subparsers.add_parser("summary", help="気分天気の種類とサンプルを表示")

    return parser.parse_args(argv)


def main():
    args = parse_args(sys.argv[1:])
    if args.command == "show":
        print_mood_weather()
    elif args.command == "list":
        list_mood_weathers()
    elif args.command == "summary":
        summary()
    else:
        print("不明なコマンドです。--helpを参照してください。", file=sys.stderr)
        sys.exit(1)

if __name__ == '__main__':
    main()
