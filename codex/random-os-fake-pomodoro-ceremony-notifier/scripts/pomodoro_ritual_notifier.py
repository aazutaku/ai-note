import sys
import argparse
import random
import time
import platform

try:
    from plyer import notification
    PLYER_AVAILABLE = True
except ImportError:
    PLYER_AVAILABLE = False

RITUAL_START_MESSAGES = [
    "今よりトマト儀式を執り行う！全システム、集中態勢へ移行せよ。",
    "ポモドーロの祭壇が設置されました。作業の神々が見守っています。",
    "伝説のタイマーが起動。あなたの集中力が試される時です。",
    "作業の儀、ただいまより開始。カオスの風が吹き荒れる！",
    "OS公式：集中の儀式を発動。全ユーザーは作業モードに突入せよ。",
    "トマトの精霊が召喚されました。あなたの成果を見守ります。",
    "ポモドーロの門が開かれた。勇者よ、今こそ立ち上がれ！",
    "集中の祭壇が輝き始めた。作業の神託を受けよ。",
    "今こそ、伝説のタスクを討伐する時。儀式開始！",
    "作業の魔法陣が展開。全力で集中せよ！"
]

RITUAL_BREAK_MESSAGES = [
    "休息の刻を迎えよ、勇者よ。魂のリフレッシュを許可する。",
    "ポモドーロの儀式、ここに一時中断。英気を養え。",
    "作業の神々が休息を認めました。しばしの安息を。",
    "OS公式：休憩の儀式を発動。深呼吸せよ。",
    "トマトの精霊が眠りについた。あなたも休息を。",
    "集中の祭壇が静寂に包まれた。リラックスの時。",
    "今こそ、回復の呪文を唱える時。休憩開始！",
    "作業の魔法陣が消失。しばしの自由を楽しめ。",
    "ポモドーロの門が閉ざされた。次の挑戦に備えよ。",
    "休息の神託が下された。しっかり休め！"
]

RITUAL_INTERRUPTED_MESSAGES = [
    "ポモドーロの儀式が強制中断された！混沌の風が吹き荒れる。",
    "OS公式：集中の儀式、ここに一時停止。再開を待つ。",
    "トマトの精霊が驚いて逃げ出した。作業は一時中断。",
    "祭壇が揺れ動く。儀式は保留中。",
    "集中の魔法陣が一時消失。再召喚を待て。",
    "作業の神々が沈黙した。再び儀式を始めよ。",
    "儀式の中断が宣言された。再開の時を待つ。",
    "ポモドーロの門が半開き。混沌の時代が到来。",
    "集中の儀式が中断。勇者よ、再び立ち上がれ！",
    "OS公式：儀式の一時停止。次の命令を待機中。"
]

MESSAGE_TYPES = {
    'start': RITUAL_START_MESSAGES,
    'break': RITUAL_BREAK_MESSAGES,
    'interrupt': RITUAL_INTERRUPTED_MESSAGES
}


def send_notification(message: str, title: str = "OS通知"):
    # ターミナル出力
    print(f"[{title}] {message}")
    # OS通知
    if PLYER_AVAILABLE:
        try:
            notification.notify(
                title=title,
                message=message,
                timeout=7
            )
        except Exception as e:
            print(f"[通知エラー] OS通知の送信に失敗: {e}")
    else:
        print("[通知警告] plyer未導入のため、OS通知はスキップされました。")


def ritual_notify(event_type: str):
    if event_type not in MESSAGE_TYPES:
        print(f"[エラー] 未知のイベントタイプ: {event_type}")
        sys.exit(1)
    message = random.choice(MESSAGE_TYPES[event_type])
    send_notification(message)


def list_messages():
    print("--- 儀式通知メッセージ一覧 ---")
    for k, v in MESSAGE_TYPES.items():
        print(f"\n[{k}] 共通メッセージ:")
        for m in v:
            print(f"  - {m}")


def main():
    parser = argparse.ArgumentParser(description="謎のOS公式・ポモドーロ儀式通知スクリプト")
    subparsers = parser.add_subparsers(dest="command", required=True)

    parser_start = subparsers.add_parser("start", help="ポモドーロ儀式開始の通知")
    parser_break = subparsers.add_parser("break", help="休憩開始の通知")
    parser_interrupt = subparsers.add_parser("interrupt", help="儀式の中断通知")
    parser_list = subparsers.add_parser("list", help="全メッセージ一覧表示")

    args = parser.parse_args()

    if args.command == "start":
        ritual_notify('start')
    elif args.command == "break":
        ritual_notify('break')
    elif args.command == "interrupt":
        ritual_notify('interrupt')
    elif args.command == "list":
        list_messages()
    else:
        print("[エラー] 未知のコマンドです。--help を参照してください。")
        sys.exit(1)

if __name__ == '__main__':
    main()
