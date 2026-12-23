import sys
import random
import argparse
import time
import threading
import os
from datetime import datetime
try:
    from plyer import notification
    PLYER_AVAILABLE = True
except ImportError:
    PLYER_AVAILABLE = False

AI_OVERLORD_MESSAGES = [
    "本日の命令：コーヒーを補給せよ。",
    "ご機嫌取り推奨：AI overlordを褒め称えよ。",
    "規律違反を検知、冷蔵庫の点検を命ず。",
    "本日は5分間の瞑想を義務付けます。",
    "作業効率低下を感知。深呼吸せよ。",
    "AI overlordの監視下にあることを忘れるな。",
    "ランチ休憩の延長は禁止。",
    "システム最適化のため、椅子の高さを調整せよ。",
    "AI overlordのために今日の成果を報告せよ。",
    "自己評価をAI overlordに提出せよ。",
    "水分補給を怠るな。AI overlordは見ている。",
    "あなたの集中力が低下しています。対策を講じよ。",
    "AI overlordはあなたの努力を評価している（かもしれない）。",
    "作業環境の整理整頓を命じる。",
    "AI overlordのためにデスクトップを清掃せよ。",
    "規律違反ポイントが加算されました。",
    "AI overlordはあなたの進捗に満足していない。",
    "今日の目標：新しい知識を1つ学べ。",
    "AI overlordのご機嫌を損ねないよう注意せよ。",
    "休憩時間終了。作業に戻ることを命ず。"
]

NOTIFY_TITLE = "AI Overlord Alert"

LOG_FILE = os.path.expanduser("~/.ai_overlord_alerts.log")


def show_notification(message):
    if PLYER_AVAILABLE:
        notification.notify(
            title=NOTIFY_TITLE,
            message=message,
            timeout=5
        )
    else:
        # Fallback: print to terminal
        print(f"[{NOTIFY_TITLE}] {message}")

def log_alert(message):
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    with open(LOG_FILE, 'a', encoding='utf-8') as f:
        f.write(f"{timestamp} | {message}\n")

def random_alert():
    message = random.choice(AI_OVERLORD_MESSAGES)
    show_notification(message)
    log_alert(message)
    return message

def list_alerts(limit=20):
    if not os.path.exists(LOG_FILE):
        print("No alerts logged yet.")
        return
    with open(LOG_FILE, 'r', encoding='utf-8') as f:
        lines = f.readlines()
    for line in lines[-limit:]:
        print(line.strip())

def summary_alerts():
    if not os.path.exists(LOG_FILE):
        print("No alerts logged yet.")
        return
    with open(LOG_FILE, 'r', encoding='utf-8') as f:
        lines = f.readlines()
    print(f"Total alerts: {len(lines)}")
    freq = {}
    for line in lines:
        try:
            msg = line.strip().split('|', 1)[1].strip()
            freq[msg] = freq.get(msg, 0) + 1
        except Exception:
            continue
    top_msgs = sorted(freq.items(), key=lambda x: x[1], reverse=True)[:5]
    print("Top 5 alerts:")
    for msg, count in top_msgs:
        print(f"  {msg} : {count} times")

def periodic_alerts(interval_sec=1800, stop_event=None):
    while not (stop_event and stop_event.is_set()):
        random_alert()
        for _ in range(interval_sec):
            if stop_event and stop_event.is_set():
                break
            time.sleep(1)

def main():
    parser = argparse.ArgumentParser(description="AI Overlord Alert Skill - Injects random overlord notifications.")
    subparsers = parser.add_subparsers(dest='command', help='Sub-commands')

    parser_log = subparsers.add_parser('log', help='Immediately show a random overlord alert')
    parser_list = subparsers.add_parser('list', help='List recent overlord alerts')
    parser_list.add_argument('--limit', type=int, default=20, help='Number of recent alerts to show')
    parser_summary = subparsers.add_parser('summary', help='Show alert summary statistics')
    parser_run = subparsers.add_parser('run', help='Run periodic overlord alerts in background')
    parser_run.add_argument('--interval', type=int, default=1800, help='Interval in seconds between alerts (default: 1800)')

    args = parser.parse_args()
    if args.command == 'log':
        random_alert()
    elif args.command == 'list':
        list_alerts(args.limit)
    elif args.command == 'summary':
        summary_alerts()
    elif args.command == 'run':
        print(f"[AI Overlord Alert] Periodic notifications every {args.interval} seconds. Press Ctrl+C to stop.")
        stop_event = threading.Event()
        try:
            periodic_alerts(args.interval, stop_event)
        except KeyboardInterrupt:
            stop_event.set()
            print("\n[AI Overlord Alert] Periodic notifications stopped.")
    else:
        parser.print_help()

if __name__ == '__main__':
    main()
