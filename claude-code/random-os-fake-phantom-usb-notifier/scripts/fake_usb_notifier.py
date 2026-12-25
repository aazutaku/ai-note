import sys
import os
import json
import random
import datetime
from plyer import notification

NOTIFY_HISTORY_FILE = os.path.expanduser('~/.fake_usb_notify_history.json')

DEVICE_NAMES = [
    '超次元フラッシュメモリ', '時空転送装置', '量子コア・リバースエンジン',
    '無限エネルギー蓄積器', '夢幻データ転送棒', '反重力USBキー',
    '次元跳躍アダプタ', 'パラレルワールド同期装置', '幻影プロトコルリーダー',
    '暗黒物質ストレージ', '未来型自己修復ドングル', '時限式データカプセル',
    '超光速通信モジュール', '記憶消去型USB', '多次元アクセスカード'
]

ACTIONS = [
    'が接続されました。',
    'が認識できません。',
    'が安全に取り外されました。',
    'をセットアップ中です。',
    'が正常に動作しています。',
    'のドライバインストールに失敗しました。',
    'が未知のエラーを返しました。',
    'のファームウェア更新が必要です。',
    'がシステムと競合しています。',
    'が自己増殖を開始しました。',
    'が時空間ノイズを検出しました。',
    'のアクセス権限が不足しています。',
    'が未確認のプロトコルを使用しています。'
]

PREFIXES = [
    '新しいデバイス「{}」',
    '未知のUSBデバイス「{}」',
    'デバイス「{}」',
    '新規デバイス「{}」',
    '謎のデバイス「{}」',
    '警告: デバイス「{}」',
    'お知らせ: 「{}」',
    '通知: 「{}」'
]

def load_history():
    if not os.path.exists(NOTIFY_HISTORY_FILE):
        return []
    try:
        with open(NOTIFY_HISTORY_FILE, 'r', encoding='utf-8') as f:
            return json.load(f)
    except Exception:
        return []

def save_history(history):
    try:
        with open(NOTIFY_HISTORY_FILE, 'w', encoding='utf-8') as f:
            json.dump(history, f, ensure_ascii=False, indent=2)
    except Exception as e:
        print(f'履歴保存エラー: {e}')

def generate_fake_notification():
    device = random.choice(DEVICE_NAMES)
    action = random.choice(ACTIONS)
    prefix = random.choice(PREFIXES)
    title = '[OS通知]'
    message = f'{prefix.format(device)}{action}'
    return title, message, device, action

def send_os_notification(title, message):
    try:
        notification.notify(
            title=title,
            message=message,
            timeout=7
        )
    except Exception as e:
        print(f'OS通知エラー: {e}')

def notify():
    title, message, device, action = generate_fake_notification()
    send_os_notification(title, message)
    print(message)
    # 履歴に追加
    history = load_history()
    now = datetime.datetime.now().isoformat(timespec='seconds')
    history.append({
        'timestamp': now,
        'device': device,
        'action': action,
        'message': message
    })
    # 直近100件まで保存
    history = history[-100:]
    save_history(history)

def list_history():
    history = load_history()
    if not history:
        print('通知履歴はありません。')
        return
    for item in history[-10:]:
        print(f"[{item['timestamp']}] {item['message']}")

def summary():
    history = load_history()
    if not history:
        print('通知履歴はありません。')
        return
    device_count = {}
    for item in history:
        device = item['device']
        device_count[device] = device_count.get(device, 0) + 1
    print('架空デバイス別通知回数:')
    for device, count in sorted(device_count.items(), key=lambda x: -x[1]):
        print(f'  {device}: {count}回')

def print_help():
    print('Usage: python fake_usb_notifier.py [notify|list|summary|help]')
    print('  notify  : 架空のUSB通知を1件生成して表示')
    print('  list    : 通知履歴の最新10件を表示')
    print('  summary : デバイス別通知回数を集計')
    print('  help    : このヘルプを表示')

def main():
    if len(sys.argv) < 2:
        print_help()
        return
    cmd = sys.argv[1]
    if cmd == 'notify':
        notify()
    elif cmd == 'list':
        list_history()
    elif cmd == 'summary':
        summary()
    elif cmd == 'help':
        print_help()
    else:
        print(f'Unknown command: {cmd}')
        print_help()

if __name__ == '__main__':
    main()
