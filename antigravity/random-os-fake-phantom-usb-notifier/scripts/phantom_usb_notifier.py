import argparse
import random
import sys
import platform
import time

try:
    from plyer import notification
    PLYER_AVAILABLE = True
except ImportError:
    PLYER_AVAILABLE = False

device_names = [
    "超次元フラッシュメモリ",
    "時空転送装置",
    "量子猫型メモリ",
    "無限ループUSB",
    "エントロピー発生器",
    "反重力アダプタ",
    "パラレルワールドブリッジ",
    "ブラックホールドライブ",
    "シュレディンガーのUSB",
    "テレポートスティック",
    "夢幻ストレージ",
    "カオス同期器",
    "次元断層リーダー",
    "ファントムキー",
    "ダークマターUSB",
    "時空間バッファ",
    "ミーム拡散装置",
    "メタバースリンク",
    "異次元ポート",
    "情報生命体インターフェース"
]

descriptions = [
    "このデバイスは過去と未来のファイルを同時に同期します。",
    "観測されるまで内容が確定しません。",
    "仮想現実と現実世界をシームレスに接続します。",
    "データはブラックホール内に保存されます。",
    "認識できない信号を発しています。",
    "物理法則を一時的に無視します。",
    "このデバイスは存在しない可能性があります。",
    "接続すると時空が歪みます。",
    "状態が観測されるまで内容は不明です。",
    "全てのパラレルワールドに同時アクセスします。",
    "無限に増殖するファイルを生成します。",
    "情報のエントロピーが増大します。",
    "このデバイスは自己消滅する場合があります。",
    "接続時に現実が書き換えられることがあります。",
    "物理的な形状が安定しません。",
    "データ転送速度は理論上無限大です。",
    "ユーザーの意識と同期します。",
    "このデバイスは観測者によってのみ存在します。",
    "未知のプロトコルで通信します。",
    "接続に成功した場合、通知は現実には現れません。"
]

os_prefixes = [
    "[OS Notification]",
    "[架空USB通知]",
    "[Phantom USB]",
    "[Fake Device Alert]",
    "[幻のデバイス通知]"
]

def random_device():
    name = random.choice(device_names)
    desc = random.choice(descriptions)
    return name, desc

def notify_os(title, message):
    if PLYER_AVAILABLE:
        try:
            notification.notify(
                title=title,
                message=message,
                app_name="Phantom USB Notifier",
                timeout=7
            )
        except Exception as e:
            print(f"[通知エラー] OS通知に失敗: {e}")
    else:
        print(f"[通知未対応] plyerがインストールされていません。ターミナル出力のみ対応します。")

def print_terminal(prefix, name, desc):
    print(f"{prefix} 新しいデバイス『{name}』が接続されました。")
    print(f"説明: {desc}\n")

def fake_usb_event():
    name, desc = random_device()
    prefix = random.choice(os_prefixes)
    if PLYER_AVAILABLE:
        notify_os(f"新しいデバイス『{name}』が接続されました", desc)
    print_terminal(prefix, name, desc)

def fake_usb_error_event():
    name, desc = random_device()
    prefix = random.choice(os_prefixes)
    error_message = f"未知のUSBデバイス『{name}』が認識できません。"
    if PLYER_AVAILABLE:
        notify_os(error_message, desc)
    print(f"{prefix} {error_message}")
    print(f"説明: {desc}\n")

def list_devices(n=5):
    print("=== 最近の架空デバイス候補 ===")
    for _ in range(n):
        name, desc = random_device()
        print(f"- {name}: {desc}")

def summary():
    print("このSkillは、実在しないUSBデバイス接続通知をランダム生成し、OS通知またはターミナルに出力します。\n")
    print("plyerがインストールされていればクロスプラットフォームでOS通知が利用可能です。\n")
    print("通知内容は完全に架空であり、実際のデバイス管理には一切影響しません。\n")

def main():
    parser = argparse.ArgumentParser(description="架空USBデバイス通知スクリプト")
    subparsers = parser.add_subparsers(dest="command", required=True)

    parser_notify = subparsers.add_parser("notify", help="架空USB接続通知を1回発生させる")
    parser_error = subparsers.add_parser("error", help="架空USB認識エラー通知を1回発生させる")
    parser_list = subparsers.add_parser("list", help="ランダムな架空デバイス候補を表示")
    parser_list.add_argument("-n", type=int, default=5, help="表示件数")
    parser_summary = subparsers.add_parser("summary", help="Skill概要を表示")
    parser_demo = subparsers.add_parser("demo", help="5秒おきに3回ランダム通知を発生させるデモ")

    args = parser.parse_args()

    if args.command == "notify":
        fake_usb_event()
    elif args.command == "error":
        fake_usb_error_event()
    elif args.command == "list":
        list_devices(args.n)
    elif args.command == "summary":
        summary()
    elif args.command == "demo":
        for i in range(3):
            if random.random() < 0.5:
                fake_usb_event()
            else:
                fake_usb_error_event()
            time.sleep(5)
    else:
        parser.print_help()

if __name__ == '__main__':
    main()
