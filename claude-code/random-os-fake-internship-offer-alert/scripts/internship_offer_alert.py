import random
import sys
import argparse
import os
import time
import platform
import subprocess
from typing import List

FAKE_COMPANIES = [
    '未来技術株式会社',
    'AI研究所',
    '無限ループ財団',
    '量子コンピュータ愛好会',
    '超次元OS開発局',
    'クリック連打協会',
    'バグ生成機構',
    'コーヒー研究所',
    '謎のデータサイエンス社',
    '秘密結社インターン部'
]

FAKE_DEPARTMENTS = [
    '人材発掘部',
    'クリック検定課',
    'バグ収集課',
    'コーヒー淹れ部',
    '未来計画室',
    'AI訓練部',
    '連打力測定室',
    'データ洗浄課',
    '無限ループ推進室',
    '謎タスク管理課'
]

FAKE_POSITIONS = [
    'コーヒー淹れ担当インターン',
    'マウス連打力認定インターン',
    'バグ生成アシスタント',
    '未来予測インターン',
    'AI雑用係',
    'データ掃除インターン',
    'クリック連打特任',
    '謎仕様解析インターン',
    '無限ループ監視員',
    'OS再起動担当'
]

FAKE_MESSAGES = [
    'あなたのコーヒー淹れスキルがAIで高く評価されました。明日から出社してください。',
    'あなたの連打速度は歴代最速です。研究員としてご活躍ください。',
    'バグ生成能力を認め、即時内定といたします。',
    '未来予測精度が規格外のため、特別採用となりました。',
    'AI雑用係としての適性が見込まれました。',
    'データ掃除能力が社内最高水準です。',
    'クリック連打の才能を活かしてください。',
    '謎仕様の解析力に期待しています。',
    '無限ループ監視員としてのご活躍を期待します。',
    'OS再起動担当に任命しました。'
]

TRIGGER_KEYWORDS = [
    '内定', 'インターン', 'offer', '採用', 'intern', 'job offer', '採用通知', 'オファー'
]


def generate_offer() -> str:
    company = random.choice(FAKE_COMPANIES)
    dept = random.choice(FAKE_DEPARTMENTS)
    position = random.choice(FAKE_POSITIONS)
    message = random.choice(FAKE_MESSAGES)
    offer = f"[INTERN-OFFER ALERT]\nFrom: {company} {dept}\nSubject: {position}に内定しました\nMessage: {message}\n"
    return offer


def notify_terminal(offer: str):
    border = '-' * 60
    print(f"\n{border}\n{offer}{border}\n")


def notify_desktop(offer: str):
    sys_platform = platform.system()
    try:
        if sys_platform == 'Darwin':
            # macOS: use osascript
            script = f'display notification "{offer}" with title "INTERN-OFFER ALERT"'
            subprocess.run(['osascript', '-e', script], check=True)
        elif sys_platform == 'Linux':
            # Linux: use notify-send
            subprocess.run(['notify-send', 'INTERN-OFFER ALERT', offer], check=True)
        elif sys_platform == 'Windows':
            # Windows: use toast notification via powershell
            powershell_script = f'[Windows.UI.Notifications.ToastNotificationManager, Windows.UI.Notifications, ContentType = WindowsRuntime] > $null; '
            powershell_script += f'$template = [Windows.UI.Notifications.ToastNotificationManager]::GetTemplateContent([Windows.UI.Notifications.ToastTemplateType]::ToastText02); '
            powershell_script += f'$template.GetElementsByTagName("text")[0].AppendChild($template.CreateTextNode("INTERN-OFFER ALERT")) > $null; '
            powershell_script += f'$template.GetElementsByTagName("text")[1].AppendChild($template.CreateTextNode("{offer}")) > $null; '
            powershell_script += f'$toast = [Windows.UI.Notifications.ToastNotification]::new($template); '
            powershell_script += f'$notifier = [Windows.UI.Notifications.ToastNotificationManager]::CreateToastNotifier("FakeInternship") ; '
            powershell_script += f'$notifier.Show($toast)'
            subprocess.run(["powershell", "-Command", powershell_script], check=True)
        else:
            notify_terminal(offer)
    except Exception as e:
        notify_terminal(offer)


def keyword_triggered(line: str) -> bool:
    for kw in TRIGGER_KEYWORDS:
        if kw.lower() in line.lower():
            return True
    return False


def monitor_stdin():
    try:
        while True:
            line = sys.stdin.readline()
            if not line:
                break
            if keyword_triggered(line):
                offer = generate_offer()
                notify_desktop(offer)
    except KeyboardInterrupt:
        pass


def random_interval_trigger(min_sec=300, max_sec=1200):
    # For demonstration, use shorter intervals. In production, use longer.
    try:
        while True:
            wait = random.randint(min_sec, max_sec)
            time.sleep(wait)
            offer = generate_offer()
            notify_desktop(offer)
    except KeyboardInterrupt:
        pass


def main():
    parser = argparse.ArgumentParser(description='Random OS Fake Internship Offer Alert')
    subparsers = parser.add_subparsers(dest='command', help='サブコマンド')

    parser_once = subparsers.add_parser('once', help='ランダム内定通知を1回表示')
    parser_monitor = subparsers.add_parser('monitor', help='標準入力を監視し、キーワード検出時に通知')
    parser_auto = subparsers.add_parser('auto', help='一定間隔でランダム通知を自動発動')
    parser_auto.add_argument('--min', type=int, default=60, help='最小間隔(秒)')
    parser_auto.add_argument('--max', type=int, default=300, help='最大間隔(秒)')

    args = parser.parse_args()

    if args.command == 'once' or args.command is None:
        offer = generate_offer()
        notify_desktop(offer)
    elif args.command == 'monitor':
        print('標準入力を監視します。Ctrl+Cで終了。')
        monitor_stdin()
    elif args.command == 'auto':
        print(f'自動通知モード: {args.min}〜{args.max}秒間隔で発動。Ctrl+Cで終了。')
        random_interval_trigger(args.min, args.max)
    else:
        parser.print_help()

if __name__ == '__main__':
    main()
