import argparse
import random
import sys
import platform
import subprocess
from datetime import datetime

# 通知文テンプレート
CEREMONY_MESSAGES = {
    'start': [
        '公式より通達：今よりトマト儀式を執り行う！',
        '英雄よ、25分間の集中の刻が始まる。',
        '叡智の神託：作業の儀、ここに開幕！',
        'OS公式：集中の祭壇に捧げよ、あなたの時間を。',
        '伝説の管理者より：ポモドーロの扉が開かれる。',
        'システムより：トマトの加護を受けよ。',
        '運命の刻限：今こそ集中の儀を始めよ。',
        '謎のOS司祭：25分間の修行を宣言する。',
        '聖なる通知：ポモドーロの儀式、発動。',
        '未知のプロセス：作業の祭典、開始！'
    ],
    'break': [
        '休息の刻を迎えよ、勇者よ。',
        '神託：短き休憩を享受せよ。',
        'OSの祝福：あなたに5分間の癒やしを授ける。',
        '伝説の管理者：休憩の儀、ここに施行。',
        '叡智の神託：休息の祭壇が開かれた。',
        'システム通知：休憩の扉が解放された。',
        '公式声明：今こそリフレッシュの刻。',
        '謎のOS司祭：休憩の儀式を執り行う。',
        '運命の刻限：短き安息を味わえ。',
        '未知のプロセス：休息の祭典、開始！'
    ],
    'pause': [
        '謎の管理者：作業の儀、ここに中断！',
        '神託：集中の流れが一時停止した。',
        'OS公式：ポモドーロの儀式、暫しの休止。',
        '伝説の管理者：中断の儀式、発動。',
        'システム通知：作業の流れが止まった。',
        '叡智の神託：中断の祭壇が現れた。',
        '公式声明：集中の儀、暫定停止。',
        '運命の刻限：一時の静寂を。',
        '未知のプロセス：中断の祭典、開始！',
        '謎のOS司祭：作業の儀式、中断。'
    ],
    'resume': [
        '公式より通達：集中の儀、再開！',
        '英雄よ、再び作業の祭壇へ。',
        '叡智の神託：儀式の続行を宣言する。',
        'OS公式：集中の祭典、再始動。',
        '伝説の管理者：再開の儀式、発動。',
        'システム通知：作業の流れが戻った。',
        '神託：再び集中の扉が開かれた。',
        '運命の刻限：儀式の再開を祝福する。',
        '未知のプロセス：再開の祭典、開始！',
        '謎のOS司祭：作業の儀式、復活。'
    ],
    'warn': [
        '叡智の神託：残り5分、運命を刻め。',
        '公式声明：集中の儀式、終焉間近。',
        'システム通知：ラストスパートの刻。',
        '神託：残りわずかの時間を活用せよ。',
        '伝説の管理者：終わりの鐘が鳴る。',
        '運命の刻限：最後の集中を。',
        '謎のOS司祭：儀式の終焉が近い。',
        '未知のプロセス：終盤の祭典、開始！',
        'OS公式：残り時間5分。',
        '聖なる通知：間もなく儀式終了。'
    ]
}

# OSごとの通知関数
def send_notification(message):
    system = platform.system()
    try:
        if system == 'Darwin':
            subprocess.run(['osascript', '-e', f'display notification "{message}" with title "OS通知"'], check=True)
        elif system == 'Linux':
            subprocess.run(['notify-send', 'OS通知', message], check=True)
        elif system == 'Windows':
            try:
                from win10toast import ToastNotifier
                toaster = ToastNotifier()
                toaster.show_toast('OS通知', message, duration=5)
            except ImportError:
                print(f'[OS通知] {message}')
        else:
            print(f'[OS通知] {message}')
    except Exception as e:
        print(f'[OS通知] {message} (通知失敗: {e})')

# ランダム通知文生成
def generate_message(event_type):
    messages = CEREMONY_MESSAGES.get(event_type, [])
    if not messages:
        return '謎のOS公式通知：未知の儀式が発動。'
    return random.choice(messages)

# CLIサブコマンド
def handle_event(args):
    event_type = args.event
    message = generate_message(event_type)
    timestamp = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    send_notification(message)
    print(f'[{timestamp}] [OS通知] {message}')

# 履歴保存（省略可）
def list_events():
    print('このスキルは通知履歴を保存しません。')

def summary():
    print('random-os-fake-pomodoro-ceremony-notifier: ポモドーロの開始/中断/終了時に、壮大かつ意味不明な通知をランダム表示します。')

# main関数
def main():
    parser = argparse.ArgumentParser(description='謎のOS公式・ポモドーロ儀式通知スクリプト')
    subparsers = parser.add_subparsers(dest='command')

    # 通知発動
    parser_event = subparsers.add_parser('notify', help='イベント種別で通知を発動')
    parser_event.add_argument('event', choices=['start', 'break', 'pause', 'resume', 'warn'], help='イベント種別')
    parser_event.set_defaults(func=handle_event)

    # 履歴表示
    parser_list = subparsers.add_parser('list', help='通知履歴の表示（ダミー）')
    parser_list.set_defaults(func=lambda args: list_events())

    # 概要
    parser_summary = subparsers.add_parser('summary', help='Skill概要')
    parser_summary.set_defaults(func=lambda args: summary())

    args = parser.parse_args()
    if hasattr(args, 'func'):
        args.func(args)
    else:
        parser.print_help()

if __name__ == '__main__':
    main()
