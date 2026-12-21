import sys
import os
import random
import argparse
import platform
import subprocess
import time
from typing import List

# 詩人・警句データ
POETS = [
    {"name": "杜甫", "origin": "唐詩人", "quotes": [
        "静夜思、コードは静かにバグを孕む。",
        "春望、デバッグの春は遠し。",
        "人生得意須尽歓、バグもまた人生なり。"
    ]},
    {"name": "李白", "origin": "唐詩人", "quotes": [
        "月下独酌、デバッグの夜に。",
        "浮生若夢、コードもまた夢なり。",
        "長風破浪会有時、バグもまた去る時あり。"
    ]},
    {"name": "ホメロス", "origin": "古代ギリシャ詩人", "quotes": [
        "汝のエラー、神々の戯れなり。",
        "コードの海、航海はつづく。",
        "英雄もバグには勝てぬ。"
    ]},
    {"name": "謎のOS公式", "origin": "OS公式", "quotes": [
        "バグは詩であり、詩はバグである。",
        "システムは詩のごとく崩れる。",
        "警告: 詩的エラーが発生しました。"
    ]},
    {"name": "松尾芭蕉", "origin": "俳人", "quotes": [
        "古池や、バグ飛び込む、デバッグ音。",
        "行く春や、コードも旅の空。",
        "閑さや、エラーの底にしみ入るバグ。"
    ]},
    {"name": "シェイクスピア", "origin": "英国詩人", "quotes": [
        "To code or not to code, that is the question.",
        "All the world's a bug, and all the coders merely players.",
        "エラーの嵐にも、コードは止まず。"
    ]},
    {"name": "アノニマス詩人", "origin": "古代・現代", "quotes": [
        "バグは突然に。",
        "詩的なコード、詩的なバグ。",
        "エラーは詩人の友。"
    ]}
]

# ターミナル通知
TERMINAL_TEMPLATES = [
    "{origin}・{name}曰く: \"{quote}\"",
    "[{origin}] {name}: {quote}",
    "謎の警句: \"{quote}\"",
    "---\n{name}より一言: {quote}\n---"
]

# OS通知（タイトル, 本文）
OS_TEMPLATES = [
    ("{origin}・{name}", "{quote}"),
    ("謎のOS公式", "{quote}"),
    ("詩人警句", "{name}: {quote}")
]

def pick_random_poet() -> dict:
    poet = random.choice(POETS)
    quote = random.choice(poet["quotes"])
    return {"name": poet["name"], "origin": poet["origin"], "quote": quote}

def format_terminal_message(poet: dict) -> str:
    template = random.choice(TERMINAL_TEMPLATES)
    return template.format(**poet)

def format_os_notification(poet: dict) -> (str, str):
    title_tmpl, body_tmpl = random.choice(OS_TEMPLATES)
    return title_tmpl.format(**poet), body_tmpl.format(**poet)

def send_terminal_message(msg: str):
    print(msg)

def send_os_notification(title: str, message: str):
    system = platform.system()
    try:
        if system == "Darwin":  # macOS
            script = f'display notification "{message}" with title "{title}"'
            subprocess.run(["osascript", "-e", script], check=True)
        elif system == "Linux":
            subprocess.run(["notify-send", title, message], check=True)
        elif system == "Windows":
            try:
                from win10toast import ToastNotifier
                toaster = ToastNotifier()
                toaster.show_toast(title, message, duration=5)
            except ImportError:
                print("win10toast未インストール。pip install win10toast でインストールしてください。")
        else:
            print(f"OS通知未対応: {system}")
    except Exception as e:
        print(f"OS通知エラー: {e}")

def alert():
    poet = pick_random_poet()
    term_msg = format_terminal_message(poet)
    os_title, os_msg = format_os_notification(poet)
    send_terminal_message(term_msg)
    send_os_notification(os_title, os_msg)

def alert_multi(n: int, interval: float):
    for i in range(n):
        alert()
        if i < n - 1:
            time.sleep(interval)

def main():
    parser = argparse.ArgumentParser(description="謎のOS公式・古代詩人警句通知スクリプト")
    subparsers = parser.add_subparsers(dest="command")

    parser_alert = subparsers.add_parser("alert", help="1回だけ警句を通知")
    parser_multi = subparsers.add_parser("multi", help="複数回警句を通知")
    parser_multi.add_argument("-n", type=int, default=3, help="通知回数")
    parser_multi.add_argument("--interval", type=float, default=10.0, help="通知間隔(秒)")

    args = parser.parse_args()
    if args.command == "alert" or args.command is None:
        alert()
    elif args.command == "multi":
        alert_multi(args.n, args.interval)
    else:
        parser.print_help()

if __name__ == '__main__':
    main()
