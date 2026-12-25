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

# 架空デバイス名と説明のリスト
device_names = [
    "超次元フラッシュメモリ",
    "時空転送装置",
    "量子猫リーダー",
    "四次元ポートリピータ",
    "パラレルワールド通信機",
    "ブラックホールUSB",
    "反重力スティック",
    "無限ループデバイス",
    "シュレディンガーのUSB",
    "多世界同期ドングル",
    "未知のナノマシンハブ",
    "エントロピー拡散装置",
    "次元間メモリーカード",
    "夢記録インターフェース",
    "バグ生成器",
    "反実仮想デバイス",
    "量子乱数発生器",
    "ワームホールアダプタ",
    "時空間USB",
    "未知のプロトコルブリッジ"
]

device_status_templates = [
    "新しいデバイス「{name}」が接続されました。",
    "未知のUSBデバイス「{name}」を認識できません。",
    "デバイス「{name}」のドライバが見つかりません。",
    "新規デバイス「{name}」が安全に取り外されました。",
    "未承認デバイス「{name}」が検出されました。",
    "デバイス「{name}」はサポートされていません。",
    "デバイス「{name}」が異常な動作を検出しました。",
    "デバイス「{name}」のファームウェア更新が必要です。",
    "デバイス「{name}」の転送速度が規格外です。",
    "デバイス「{name}」が多次元通信を開始しました。"
]


def generate_fake_usb_notification():
    name = random.choice(device_names)
    template = random.choice(device_status_templates)
    message = template.format(name=name)
    return message


def show_notification(message, use_desktop=True):
    if use_desktop and PLYER_AVAILABLE:
        try:
            notification.notify(
                title="[OS通知]",
                message=message,
                app_name="Phantom USB Notifier",
                timeout=6
            )
        except Exception as e:
            print(f"[通知エラー] デスクトップ通知に失敗: {e}\n{message}")
    else:
        print(f"[OS通知] {message}")


def list_devices():
    print("--- 架空USBデバイス名一覧 ---")
    for idx, name in enumerate(device_names, 1):
        print(f"{idx}. {name}")


def summary():
    print("Phantom USB Notifier Skill概要:")
    print(f"- デバイス候補数: {len(device_names)}")
    print(f"- 通知パターン数: {len(device_status_templates)}")
    print(f"- デスクトップ通知: {'利用可能' if PLYER_AVAILABLE else '未インストール'}")
    print(f"- Pythonバージョン: {platform.python_version()}")
    print(f"- OS: {platform.system()} {platform.release()}")


def main():
    parser = argparse.ArgumentParser(
        description="架空のUSBデバイス通知をランダムに生成・表示します。"
    )
    subparsers = parser.add_subparsers(dest="command", required=False)

    parser_log = subparsers.add_parser("log", help="架空USB通知を1回発生させる")
    parser_log.add_argument("-n", "--number", type=int, default=1, help="通知回数 (デフォルト:1)")
    parser_log.add_argument("--no-desktop", action="store_true", help="デスクトップ通知を使わずターミナル出力のみ")
    parser_log.add_argument("--interval", type=float, default=1.5, help="通知間隔(秒)")

    parser_list = subparsers.add_parser("list", help="架空デバイス名一覧を表示")
    parser_summary = subparsers.add_parser("summary", help="Skillの概要を表示")

    args = parser.parse_args()

    if args.command == "log" or args.command is None:
        count = getattr(args, "number", 1)
        use_desktop = not getattr(args, "no_desktop", False)
        interval = getattr(args, "interval", 1.5)
        for i in range(count):
            msg = generate_fake_usb_notification()
            show_notification(msg, use_desktop=use_desktop)
            if i < count - 1:
                time.sleep(interval)
    elif args.command == "list":
        list_devices()
    elif args.command == "summary":
        summary()
    else:
        parser.print_help()

if __name__ == "__main__":
    main()
