import sys
import argparse
import random
import platform
import subprocess
import time

try:
    from plyer import notification
    PLYER_AVAILABLE = True
except ImportError:
    PLYER_AVAILABLE = False

# 儀式通知メッセージのテンプレート
CEREMONY_MESSAGES = {
    'start': [
        '今よりトマト儀式を執り行う！全システム、集中モードへ移行せよ。',
        'ポモドーロの神託：今こそ深き集中の扉を開け！',
        'OS司令部より通達：作業の儀式を開始せよ。',
        '集中の儀式、ただいまより発動。全員配置につけ。',
        '未知なる集中フェーズに突入。儀式の準備を整えよ。'
    ],
    'break': [
        '勇者よ、休息の刻を迎えよ。次なる戦いに備えよ。',
        '休憩儀式を開始。システムは一時的に沈黙する。',
        'OS公式通知：休息の儀式を執り行う。',
        '休憩の神託が下った。深呼吸せよ。',
        '休息フェーズ突入。英気を養うべし。'
    ],
    'interrupt': [
        '作業の儀式は中断された。混沌の時代が訪れる。',
        '集中の儀式、強制終了。再起動の儀を待て。',
        'OS警告：儀式中断。システムの安寧が揺らいでいる。',
        '中断の神託：勇気を持って再開せよ。',
        '儀式は一時停止。再開の刻を待て。'
    ],
    'finish': [
        'ポモドーロ儀式、完遂。勝利の凱歌を奏でよ。',
        '作業の儀式は終わった。次なる冒険に備えよ。',
        'OS公式通知：集中フェーズ完了。',
        '儀式完了。再び日常へ戻る時が来た。',
        '休憩儀式を完了。再び戦場へ戻れ、選ばれし者よ。'
    ]
}

TRIGGERS = ['start', 'break', 'interrupt', 'finish']


def select_message(trigger):
    if trigger not in CEREMONY_MESSAGES:
        trigger = random.choice(list(CEREMONY_MESSAGES.keys()))
    return '[OS公式通知] ' + random.choice(CEREMONY_MESSAGES[trigger])


def notify(message):
    os_name = platform.system()
    if PLYER_AVAILABLE:
        try:
            notification.notify(title='OS公式通知', message=message, timeout=8)
            return
        except Exception:
            pass
    # plyerがない場合や失敗時はOSごとの通知
    if os_name == 'Darwin':  # macOS
        subprocess.call(['osascript', '-e', f'display notification "{message}" with title "OS公式通知"'])
    elif os_name == 'Linux':
        subprocess.call(['notify-send', 'OS公式通知', message])
    elif os_name == 'Windows':
        try:
            from win10toast import ToastNotifier
            toaster = ToastNotifier()
            toaster.show_toast('OS公式通知', message, duration=8)
        except ImportError:
            print(message)
    else:
        print(message)


def log_event(trigger, message):
    now = time.strftime('%Y-%m-%d %H:%M:%S')
    with open('pomodoro_ceremony.log', 'a', encoding='utf-8') as f:
        f.write(f'[{now}] {trigger.upper()}: {message}\n')


def list_log():
    try:
        with open('pomodoro_ceremony.log', 'r', encoding='utf-8') as f:
            lines = f.readlines()
            for line in lines[-20:]:
                print(line.strip())
    except FileNotFoundError:
        print('ログファイルが存在しません。')


def summary_log():
    try:
        stats = {k: 0 for k in CEREMONY_MESSAGES.keys()}
        with open('pomodoro_ceremony.log', 'r', encoding='utf-8') as f:
            for line in f:
                for k in CEREMONY_MESSAGES.keys():
                    if f'{k.upper()}:' in line:
                        stats[k] += 1
        print('--- 儀式イベント集計 ---')
        for k, v in stats.items():
            print(f'{k}: {v}回')
    except FileNotFoundError:
        print('ログファイルが存在しません。')


def main():
    parser = argparse.ArgumentParser(description='Random OS Fake Pomodoro Ceremony Notifier')
    subparsers = parser.add_subparsers(dest='command')

    parser_notify = subparsers.add_parser('notify', help='指定イベントで儀式通知を発動')
    parser_notify.add_argument('trigger', choices=TRIGGERS, help='通知イベント (start/break/interrupt/finish)')

    parser_log = subparsers.add_parser('log', help='直近の儀式通知ログを表示')
    parser_summary = subparsers.add_parser('summary', help='儀式通知イベントの集計')

    args = parser.parse_args()

    if args.command == 'notify':
        message = select_message(args.trigger)
        notify(message)
        print(message)
        log_event(args.trigger, message)
    elif args.command == 'log':
        list_log()
    elif args.command == 'summary':
        summary_log()
    else:
        parser.print_help()

if __name__ == '__main__':
    main()
