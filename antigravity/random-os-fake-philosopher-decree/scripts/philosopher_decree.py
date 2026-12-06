import argparse
import random
import time
import sys
import os
from typing import List

try:
    import notify2
    NOTIFY_AVAILABLE = True
except ImportError:
    NOTIFY_AVAILABLE = False

PHILOSOPHERS = [
    ("ソクラテス", [
        "Ctrl+Zは人生の一時停止である。",
        "無知の知、それはmanコマンドの第一歩。",
        "最良の答えは、時に沈黙の中にある。"
    ]),
    ("プラトン", [
        "lsコマンドは洞窟の影を数えるに等しい。",
        "理想のディレクトリ構造は、現実には存在しない。",
        "真のファイルは見えない場所にある。"
    ]),
    ("カント", [
        "今日のバグは現象界の産物なり。",
        "rm -rfは定言命法にあらず。",
        "現象界と物自体、バグ報告にも二面あり。"
    ]),
    ("デカルト", [
        "echo \"Hello\"、我思う故に出力あり。",
        "if文、我分岐する故に存在する。",
        "デバッグゆえに我あり。"
    ]),
    ("ニーチェ", [
        "rm -rfは創造的破壊の意志なり。",
        "ls -a、深淵を覗く者は深淵にも覗かれる。",
        "バグは強き者を鍛える。"
    ]),
    ("アリストテレス", [
        "makeは目的因の現れである。",
        "main関数、全ての始まりなり。",
        "関数の徳は適切な引数にある。"
    ]),
    ("孔子", [
        "git commitは仁の実践なり。",
        "学びて時にこれを復習す、バージョン管理の道なり。",
        "善きpull requestは和をもって貴しとなす。"
    ])
]

DECREES = []
for name, sayings in PHILOSOPHERS:
    for s in sayings:
        DECREES.append((name, s))


def pick_random_decree() -> str:
    name, saying = random.choice(DECREES)
    return f"[哲学者OS通知] {name}曰く、{saying}"


def send_terminal_notification(msg: str):
    print(msg)


def send_desktop_notification(msg: str):
    if NOTIFY_AVAILABLE:
        notify2.init("Philosopher Decree")
        n = notify2.Notification("哲学者OS通知", msg)
        n.set_urgency(notify2.URGENCY_NORMAL)
        n.show()
    else:
        # Fallback to notify-send if available
        if sys.platform.startswith("linux"):
            try:
                os.system(f'notify-send "哲学者OS通知" "{msg}"')
            except Exception:
                pass


def notify(msg: str, mode: str):
    if mode == "terminal":
        send_terminal_notification(msg)
    elif mode == "desktop":
        send_desktop_notification(msg)
    else:
        send_terminal_notification(msg)


def main():
    parser = argparse.ArgumentParser(description="哲学者OS勅令通知スクリプト")
    parser.add_argument("--mode", choices=["terminal", "desktop", "both"], default="terminal", help="通知モード")
    parser.add_argument("--interval", type=int, default=1800, help="通知間隔(秒)")
    parser.add_argument("--count", type=int, default=1, help="通知回数 (0で無限)")
    parser.add_argument("--list", action="store_true", help="すべての勅令を一覧表示")
    parser.add_argument("--test", action="store_true", help="1回だけテスト通知")
    args = parser.parse_args()

    if args.list:
        for name, saying in DECREES:
            print(f"{name}: {saying}")
        sys.exit(0)

    if args.test:
        msg = pick_random_decree()
        notify(msg, args.mode if args.mode != "both" else "terminal")
        if args.mode == "both":
            notify(msg, "desktop")
        sys.exit(0)

    count = 0
    while True:
        msg = pick_random_decree()
        if args.mode == "both":
            notify(msg, "terminal")
            notify(msg, "desktop")
        else:
            notify(msg, args.mode)
        count += 1
        if args.count != 0 and count >= args.count:
            break
        time.sleep(args.interval)

if __name__ == "__main__":
    main()
