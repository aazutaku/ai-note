import sys
import random
import time
import argparse
import os

try:
    import notify2
    NOTIFY_AVAILABLE = True
except ImportError:
    NOTIFY_AVAILABLE = False

HAIKU_PARTS = {
    'first': [
        '桜散る', '春眠中', '青い画面', 'パーミッション', 'ディレクトリ', '秋の風', '夜明け前', '雲流れて', '砂時計', '静かな夜',
        'メモリ不足', '更新失敗', 'アクセス拒否', '無限ループ', '空の箱', '消えた道', '黒い窓', '時を超え', '謎の音', '沈黙の朝'
    ],
    'second': [
        'ファイル消えたり', 'タスク落ちたり', '夢の終わりに', '風に流れて', '迷いの森で', 'プロセス止まり', 'ログは沈黙', 'エラー踊り出す', 'コード崩れて', 'バグが笑う',
        '権限失い', '時が止まり', '応答なく', '画面真っ暗', '通知も来ず', 'カーネル叫び', '手が届かず', 'ネット切れて', '名前消えて', '何もせず'
    ],
    'third': [
        '存在せず', '起き上がれず', '再起動', '消え去りぬ', '見失う', '立ち尽くす', '戻れない', '止まらない', '動かざる', '終わらない',
        '見えぬバグ', '答えなく', '消えたまま', '夜が明ける', '静かなる', '空回り', '夢の中', '消えていく', '手が届かず', 'ただ静か'
    ]
}

SAVE_PATH = os.path.expanduser('~/.claude_random_os_error_haiku.log')


def generate_haiku():
    return '{}\t{}\t{}'.format(
        random.choice(HAIKU_PARTS['first']),
        random.choice(HAIKU_PARTS['second']),
        random.choice(HAIKU_PARTS['third'])
    )


def notify_haiku(haiku, method='auto'):
    if method == 'terminal' or not NOTIFY_AVAILABLE:
        print(haiku)
    elif method == 'desktop' and NOTIFY_AVAILABLE:
        notify2.init('Random OS Fake Error Haiku Notifier')
        n = notify2.Notification('謎のOSエラー俳句', haiku)
        n.show()
    else:
        # auto: try desktop, fallback terminal
        if NOTIFY_AVAILABLE:
            notify2.init('Random OS Fake Error Haiku Notifier')
            n = notify2.Notification('謎のOSエラー俳句', haiku)
            n.show()
        else:
            print(haiku)


def save_haiku(haiku):
    with open(SAVE_PATH, 'a', encoding='utf-8') as f:
        f.write(haiku + '\n')


def list_saved():
    if not os.path.exists(SAVE_PATH):
        print('保存された俳句はありません。')
        return
    with open(SAVE_PATH, encoding='utf-8') as f:
        for line in f:
            print(line.strip())


def summary_saved():
    if not os.path.exists(SAVE_PATH):
        print('保存された俳句はありません。')
        return
    with open(SAVE_PATH, encoding='utf-8') as f:
        lines = f.readlines()
    print(f'保存俳句数: {len(lines)}')
    if lines:
        print('最新の俳句:')
        print(lines[-1].strip())


def interval_mode(interval, count, save, method):
    try:
        for i in range(count if count > 0 else 1000000):
            haiku = generate_haiku()
            notify_haiku(haiku, method)
            if save:
                save_haiku(haiku)
            time.sleep(interval * 60)
    except KeyboardInterrupt:
        print('\n定期俳句モードを終了します。')


def main():
    parser = argparse.ArgumentParser(description='謎のOSエラー俳句をランダム生成・通知')
    subparsers = parser.add_subparsers(dest='command')

    parser_run = subparsers.add_parser('run', help='俳句を1つ表示')
    parser_run.add_argument('--save', action='store_true', help='生成した俳句を保存')
    parser_run.add_argument('--method', choices=['auto', 'terminal', 'desktop'], default='auto', help='通知方法')

    parser_interval = subparsers.add_parser('interval', help='定期的に俳句を表示')
    parser_interval.add_argument('--interval', type=int, default=10, help='分単位の間隔 (デフォルト10)')
    parser_interval.add_argument('--count', type=int, default=0, help='繰り返し回数 (0は無限)')
    parser_interval.add_argument('--save', action='store_true', help='生成した俳句を保存')
    parser_interval.add_argument('--method', choices=['auto', 'terminal', 'desktop'], default='auto', help='通知方法')

    parser_list = subparsers.add_parser('list', help='保存された俳句を一覧表示')
    parser_summary = subparsers.add_parser('summary', help='保存俳句の概要を表示')

    args = parser.parse_args()

    if args.command == 'run' or args.command is None:
        haiku = generate_haiku()
        notify_haiku(haiku, getattr(args, 'method', 'auto'))
        if getattr(args, 'save', False):
            save_haiku(haiku)
    elif args.command == 'interval':
        interval_mode(args.interval, args.count, args.save, args.method)
    elif args.command == 'list':
        list_saved()
    elif args.command == 'summary':
        summary_saved()
    else:
        parser.print_help()

if __name__ == '__main__':
    main()
