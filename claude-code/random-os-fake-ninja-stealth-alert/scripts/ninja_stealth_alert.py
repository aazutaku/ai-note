import argparse
import os
import random
import sys
import json
import datetime
from pathlib import Path

try:
    from plyer import notification
    PLYER_AVAILABLE = True
except ImportError:
    PLYER_AVAILABLE = False

ALERTS = [
    "忍者部隊がコードベースに潜入中...警戒レベル: 極秘",
    "あなたのcommitが煙玉で隠されました。追跡不能!",
    "PRが忍法・分身の術を発動。どれが本物か判別不可能。",
    "ビルドログに手裏剣が刺さっています。ご注意を。",
    "忍者が静かにmergeを監視中...",
    "CIパイプラインに忍者の足跡が残されています。",
    "テストカバレッジが忍法・隠れ蓑の術で不可視化!",
    "push時に煙玉が炸裂。ログが一時的に見えません。",
    "deploy先で忍者がサーバーを監視中。静かに!",
    "あなたのbranchが忍法・分身で2つに増殖。"
]

HISTORY_PATH = Path.home() / ".ninja_stealth_alert_history.json"

TRIGGER_KEYWORDS = [
    "commit", "push", "pull", "pr", "merge", "build", "test", "deploy"
]

MAX_HISTORY = 100


def load_history():
    if HISTORY_PATH.exists():
        try:
            with open(HISTORY_PATH, 'r', encoding='utf-8') as f:
                return json.load(f)
        except Exception:
            return []
    return []


def save_history(history):
    try:
        with open(HISTORY_PATH, 'w', encoding='utf-8') as f:
            json.dump(history[-MAX_HISTORY:], f, ensure_ascii=False, indent=2)
    except Exception:
        pass


def pick_random_alert():
    return random.choice(ALERTS)


def show_notification(alert):
    title = "OS Ninja Stealth Alert"
    if PLYER_AVAILABLE:
        try:
            notification.notify(title=title, message=alert, timeout=8)
        except Exception:
            print(f"[{title}]\n{alert}")
    else:
        print(f"[{title}]\n{alert}")


def should_trigger_implicit(args):
    cmd = ' '.join(args).lower()
    return any(kw in cmd for kw in TRIGGER_KEYWORDS)


def log_alert(alert):
    history = load_history()
    entry = {
        "timestamp": datetime.datetime.now().isoformat(),
        "alert": alert
    }
    history.append(entry)
    save_history(history)


def list_history():
    history = load_history()
    for entry in history[-20:]:
        ts = entry["timestamp"]
        alert = entry["alert"]
        print(f"[{ts}] {alert}")


def summary():
    history = load_history()
    print(f"合計発動回数: {len(history)}")
    counter = {}
    for entry in history:
        alert = entry["alert"]
        counter[alert] = counter.get(alert, 0) + 1
    for alert, count in sorted(counter.items(), key=lambda x: -x[1]):
        print(f"{alert} : {count}回")


def main():
    parser = argparse.ArgumentParser(description="OS Ninja Stealth Alert - 忍者警告ジョーク通知ツール")
    subparsers = parser.add_subparsers(dest='command')

    parser_alert = subparsers.add_parser('alert', help='今すぐ忍者警告を出す')
    parser_alert.add_argument('--message', type=str, default=None, help='特定のメッセージで警告')

    parser_list = subparsers.add_parser('list', help='発動履歴を表示')
    parser_summary = subparsers.add_parser('summary', help='発動履歴のサマリー')

    args, rest = parser.parse_known_args()

    if args.command == 'alert':
        alert = args.message if args.message else pick_random_alert()
        show_notification(alert)
        log_alert(alert)
    elif args.command == 'list':
        list_history()
    elif args.command == 'summary':
        summary()
    else:
        # 暗黙発動判定
        if should_trigger_implicit(sys.argv):
            alert = pick_random_alert()
            show_notification(alert)
            log_alert(alert)
        else:
            parser.print_help()

if __name__ == '__main__':
    main()
