import os
import sys
import random
import argparse
import time
from pathlib import Path

try:
    from playsound import playsound
except ImportError:
    print('playsoundライブラリが必要です。pip install playsound でインストールしてください。')
    sys.exit(1)

try:
    import notify2
except ImportError:
    notify2 = None

SOUND_DIR = Path(__file__).parent / 'sounds'
SOUND_FILES = [
    'mysterious_fanfare_003.wav',
    'retro_appliance_boot_01.wav',
    'unknown_achievement_002.wav',
    'system_blessing_bell_01.wav',
    'enigmatic_success_005.wav',
    'vintage_startup_04.wav',
    'phantom_os_jingle_02.wav',
    'secret_reward_06.wav',
    'fake_error_chime_07.wav',
    'legendary_unlock_08.wav'
]

NOTIFY_MESSAGES = [
    '今、あなたの作業に祝福の鐘が鳴る',
    'OSの機嫌が良くなった気がする',
    'システムが何かを成し遂げた気がする',
    '謎の成功音が響き渡る',
    'あなたの努力にOSが反応した',
    '何かがアンロックされた…かもしれない',
    '昭和家電の霊が宿る',
    '正体不明のファンファーレ',
    '現実が一瞬バグった',
    'OSの深層から声が聞こえる'
]

HISTORY_FILE = Path.home() / '.mysterious_sound_notifier_history.log'


def play_random_sound_and_notify():
    sound_file = SOUND_DIR / random.choice(SOUND_FILES)
    message = random.choice(NOTIFY_MESSAGES)
    print(f'[通知] {message}')
    print(f'[サウンド] {sound_file.name} を再生中...')
    if notify2:
        try:
            notify2.init('Mysterious Notifier')
            n = notify2.Notification('謎のOS通知', message)
            n.show()
        except Exception as e:
            print(f'通知に失敗しました: {e}')
    try:
        playsound(str(sound_file))
    except Exception as e:
        print(f'サウンド再生に失敗しました: {e}')
    log_history(message, sound_file.name)


def log_history(message, sound_filename):
    try:
        with open(HISTORY_FILE, 'a', encoding='utf-8') as f:
            f.write(f'{time.strftime("%Y-%m-%d %H:%M:%S")}\t{message}\t{sound_filename}\n')
    except Exception as e:
        print(f'履歴の保存に失敗しました: {e}')


def list_sounds():
    print('利用可能な効果音:')
    for f in SOUND_FILES:
        print(f' - {f}')


def show_summary():
    if not HISTORY_FILE.exists():
        print('発動履歴はまだありません。')
        return
    try:
        with open(HISTORY_FILE, 'r', encoding='utf-8') as f:
            lines = f.readlines()[-10:]
            print('最近の発動履歴(直近10件):')
            for line in lines:
                print(line.strip())
    except Exception as e:
        print(f'履歴の読込に失敗しました: {e}')


def ensure_sound_files():
    if not SOUND_DIR.exists():
        SOUND_DIR.mkdir(parents=True, exist_ok=True)
    for fname in SOUND_FILES:
        fpath = SOUND_DIR / fname
        if not fpath.exists():
            # ダミーの無音wavファイルを生成（実際の効果音は別途配置）
            with open(fpath, 'wb') as f:
                f.write(b'RIFF\x24\x00\x00\x00WAVEfmt \x10\x00\x00\x00\x01\x00\x01\x00D\xac\x00\x00D\xac\x00\x00\x01\x00\x08\x00data\x00\x00\x00\x00')


def main():
    parser = argparse.ArgumentParser(description='謎のOS公式・ミステリアス効果音通知スキル')
    subparsers = parser.add_subparsers(dest='command')

    parser_play = subparsers.add_parser('play', help='ランダムな効果音通知を即時発動')
    parser_list = subparsers.add_parser('list', help='利用可能な効果音一覧を表示')
    parser_summary = subparsers.add_parser('summary', help='最近の発動履歴を表示')

    args = parser.parse_args()

    ensure_sound_files()

    if args.command == 'play' or args.command is None:
        play_random_sound_and_notify()
    elif args.command == 'list':
        list_sounds()
    elif args.command == 'summary':
        show_summary()
    else:
        parser.print_help()

if __name__ == '__main__':
    main()
