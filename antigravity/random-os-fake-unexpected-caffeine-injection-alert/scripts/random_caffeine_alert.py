import sys
import time
import random
import argparse
import threading
from datetime import datetime
try:
    from plyer import notification
    PLYER_AVAILABLE = True
except ImportError:
    PLYER_AVAILABLE = False

CAFFEINE_MESSAGES = [
    {
        'title': 'OS ALERT',
        'body': '重要: 本端末にカフェインが強制注入されました。\n副作用: テンション暴走の可能性あり。ご注意ください。'
    },
    {
        'title': 'OS NOTICE',
        'body': 'システムが謎のカフェイン波を検出しました。\n作業効率が一時的に上昇するかもしれません。'
    },
    {
        'title': 'OS WARNING',
        'body': 'カフェイン注入イベント発生: 眠気に抗えません。'
    },
    {
        'title': 'OS SYSTEM',
        'body': 'カフェインレベルが臨界点に到達しました。\n作業速度が一時的に加速します。'
    },
    {
        'title': 'OS INFO',
        'body': '本日2回目のカフェイン注入が確認されました。\n過剰摂取にご注意ください。'
    },
    {
        'title': 'OS ALERT',
        'body': '未知のカフェインソースからの信号を受信しました。\n意識レベルに変化が生じる可能性があります。'
    },
    {
        'title': 'OS NOTICE',
        'body': 'カフェイン注入イベント: 眠気バリア発動中。\n作業効率の向上にご期待ください。'
    },
    {
        'title': 'OS WARNING',
        'body': 'カフェイン波動が端末全体に拡散中。\n副作用: テンション急上昇。'
    },
    {
        'title': 'OS SYSTEM',
        'body': '自動カフェイン注入が完了しました。\nしばらく休憩をお控えください。'
    },
    {
        'title': 'OS INFO',
        'body': 'カフェイン注入ログ: 成功。\n次回の注入タイミングは未定です。'
    }
]

MIN_INTERVAL = 300  # 5分
MAX_INTERVAL = 1800 # 30分


def random_interval():
    return random.randint(MIN_INTERVAL, MAX_INTERVAL)


def pick_random_message():
    return random.choice(CAFFEINE_MESSAGES)


def show_notification(title, body):
    if PLYER_AVAILABLE:
        notification.notify(title=title, message=body, timeout=10)
    else:
        # Fallback: Print to terminal
        print(f"[{title}] {body}")


def alert_once():
    msg = pick_random_message()
    show_notification(msg['title'], msg['body'])


def alert_loop(count=None):
    i = 0
    try:
        while True:
            if count is not None and i >= count:
                break
            wait_sec = random_interval()
            time.sleep(wait_sec)
            alert_once()
            i += 1
    except KeyboardInterrupt:
        print("\n[INFO] カフェイン注入通知ループを中断しました。")


def list_messages():
    for idx, msg in enumerate(CAFFEINE_MESSAGES):
        print(f"{idx+1}. [{msg['title']}] {msg['body']}")


def summary():
    print("== カフェイン注入通知 Skill 概要 ==")
    print(f"通知パターン数: {len(CAFFEINE_MESSAGES)}")
    print(f"通知間隔: {MIN_INTERVAL//60}〜{MAX_INTERVAL//60}分 (ランダム)")
    print("plyer通知利用可: {}".format("はい" if PLYER_AVAILABLE else "いいえ (端末出力のみ)"))
    print("影響: 実害なし・演出のみ")


def parse_args():
    parser = argparse.ArgumentParser(description='Random OS Fake Unexpected Caffeine Injection Alert')
    subparsers = parser.add_subparsers(dest='command')

    parser_once = subparsers.add_parser('once', help='1回だけカフェイン通知を表示')
    parser_loop = subparsers.add_parser('loop', help='ランダム間隔で繰り返し通知')
    parser_loop.add_argument('--count', type=int, default=None, help='通知回数 (省略時は無限)')
    parser_list = subparsers.add_parser('list', help='全通知メッセージ一覧')
    parser_summary = subparsers.add_parser('summary', help='Skill概要情報')

    return parser.parse_args()


def main():
    args = parse_args()
    if args.command == 'once':
        alert_once()
    elif args.command == 'loop':
        alert_loop(count=args.count)
    elif args.command == 'list':
        list_messages()
    elif args.command == 'summary':
        summary()
    else:
        print("使い方: python random_caffeine_alert.py [once|loop|list|summary]")

if __name__ == '__main__':
    main()
