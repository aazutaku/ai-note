import sys
import argparse
import random
import time
import os
import json
from datetime import datetime

def get_mood_weather_list():
    return [
        ("快晴", "絶好調モード"),
        ("濃霧", "思考停止モード"),
        ("雷雨", "バグ多発警報"),
        ("突風", "仕様変更警戒"),
        ("砂嵐", "仕様書消失"),
        ("霧雨", "集中力低下中"),
        ("雹", "レビュー地獄"),
        ("小雨", "やる気不調"),
        ("晴れ", "平常運転"),
        ("曇り", "眠気注意"),
        ("暴風雨", "納期アラート"),
        ("虹", "バグゼロ記念"),
        ("吹雪", "仕様凍結"),
        ("雷", "コード衝撃"),
        ("台風", "会議連発"),
        ("夕立", "集中タイム"),
        ("霜", "冷静沈着"),
        ("霧", "思考迷走"),
        ("快晴", "やる気MAX"),
        ("雲", "雑務増加"),
    ]

def random_mood_weather():
    mw_list = get_mood_weather_list()
    mood, desc = random.choice(mw_list)
    return f"[ mood-weather: {mood}（{desc}） ]"

def log_mood_weather(logfile=None):
    entry = {
        "timestamp": datetime.now().isoformat(),
        "mood_weather": random_mood_weather()
    }
    if logfile:
        with open(logfile, 'a', encoding='utf-8') as f:
            f.write(json.dumps(entry, ensure_ascii=False) + '\n')
    print(entry["mood_weather"])

def list_mood_weather(logfile=None, count=10):
    if not logfile or not os.path.exists(logfile):
        print("No log file found.")
        return
    with open(logfile, 'r', encoding='utf-8') as f:
        lines = f.readlines()
    if not lines:
        print("No entries.")
        return
    for line in lines[-count:]:
        try:
            entry = json.loads(line)
            print(f"{entry['timestamp']} {entry['mood_weather']}")
        except Exception as e:
            continue

def summary_mood_weather(logfile=None):
    if not logfile or not os.path.exists(logfile):
        print("No log file found.")
        return
    counts = {}
    with open(logfile, 'r', encoding='utf-8') as f:
        for line in f:
            try:
                entry = json.loads(line)
                mw = entry['mood_weather']
                counts[mw] = counts.get(mw, 0) + 1
            except:
                continue
    if not counts:
        print("No entries.")
        return
    print("--- Mood Weather Summary ---")
    for mw, cnt in sorted(counts.items(), key=lambda x: -x[1]):
        print(f"{mw}: {cnt}回")

def bar_mode(interval=60, logfile=None):
    try:
        while True:
            mw = random_mood_weather()
            print(f"\r{mw}", end='', flush=True)
            if logfile:
                entry = {
                    "timestamp": datetime.now().isoformat(),
                    "mood_weather": mw
                }
                with open(logfile, 'a', encoding='utf-8') as f:
                    f.write(json.dumps(entry, ensure_ascii=False) + '\n')
            time.sleep(interval)
    except KeyboardInterrupt:
        print("\nStopped.")

def main():
    parser = argparse.ArgumentParser(description="Random OS Fake Mood Weather Bar")
    subparsers = parser.add_subparsers(dest='command')

    parser_log = subparsers.add_parser('log', help='ランダム気分天気を1回表示＆ログ')
    parser_log.add_argument('--logfile', type=str, default=None, help='ログファイルパス')

    parser_list = subparsers.add_parser('list', help='過去の気分天気ログを表示')
    parser_list.add_argument('--logfile', type=str, default=None, help='ログファイルパス')
    parser_list.add_argument('--count', type=int, default=10, help='表示件数')

    parser_summary = subparsers.add_parser('summary', help='気分天気の出現頻度を集計')
    parser_summary.add_argument('--logfile', type=str, default=None, help='ログファイルパス')

    parser_bar = subparsers.add_parser('bar', help='ステータスバー風に定期表示')
    parser_bar.add_argument('--interval', type=int, default=60, help='表示間隔(秒)')
    parser_bar.add_argument('--logfile', type=str, default=None, help='ログファイルパス')

    args = parser.parse_args()

    if args.command == 'log':
        log_mood_weather(args.logfile)
    elif args.command == 'list':
        list_mood_weather(args.logfile, args.count)
    elif args.command == 'summary':
        summary_mood_weather(args.logfile)
    elif args.command == 'bar':
        bar_mode(args.interval, args.logfile)
    else:
        print(random_mood_weather())

if __name__ == '__main__':
    main()
