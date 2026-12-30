import argparse
import random
import sys
import os
import platform
import subprocess
from pathlib import Path

try:
    from plyer import notification
except ImportError:
    notification = None

ZEN_PHRASES = [
    "今こそ一息、無の境地へ。",
    "考えるな、感じろ。",
    "バグもまた人生。",
    "一行のコードに、千の意味。",
    "今ここに集中せよ。",
    "雑念を捨てよ、ただ書け。",
    "リセットは恐れず、無から始めよ。",
    "動かぬコードにも意味がある。",
    "道はバグの先にあり。",
    "静寂もまた作業の一部。",
    "OSはあなたを見守っている。",
    "禅とは、何も考えないことではない。",
    "今、あなたはどこにいるか。",
    "バグは師なり。",
    "すべての出力に意味がある。",
    "一度手を止めて、深呼吸せよ。",
    "無心でコンパイルせよ。",
    "答えはコードの中にある。",
    "禅の鐘が響くとき、あなたもまた響く。",
    "考えすぎるな、ただ実行せよ。"
]

SOUND_PATHS = [
    str(Path(__file__).parent / 'zen_gong.wav'),
    '/usr/share/sounds/freedesktop/stereo/bell.oga',
    '/System/Library/Sounds/Glass.aiff',
    'C:\\Windows\\Media\\Windows Ding.wav',
]


def find_sound_file():
    for path in SOUND_PATHS:
        if os.path.exists(path):
            return path
    return None


def play_sound(sound_path):
    system = platform.system()
    try:
        if system == 'Darwin':
            subprocess.run(['afplay', sound_path], check=True)
        elif system == 'Linux':
            subprocess.run(['paplay', sound_path], check=True)
        elif system == 'Windows':
            import winsound
            winsound.PlaySound(sound_path, winsound.SND_FILENAME)
        else:
            print('[警告] サウンド再生未対応のOSです。')
    except Exception as e:
        print(f'[エラー] サウンド再生失敗: {e}')


def send_notification(title, message):
    if notification is not None:
        try:
            notification.notify(title=title, message=message, app_name='ZenGongNotifier')
        except Exception as e:
            print(f'[エラー] 通知失敗: {e}')
    else:
        print('[警告] plyer未導入のためデスクトップ通知は省略されます。')


def print_terminal(title, phrase):
    print(f'[{title}]')
    print('ゴーン...')
    print(phrase)


def main():
    parser = argparse.ArgumentParser(description='OS公式 禅の鐘通知 (random-os-fake-zen-gong-notifier)')
    parser.add_argument('--sound-off', action='store_true', help='サウンドを鳴らさない')
    parser.add_argument('--terminal', action='store_true', help='ターミナル出力のみ')
    parser.add_argument('--list-phrases', action='store_true', help='禅フレーズ一覧を表示')
    args = parser.parse_args()

    if args.list_phrases:
        print('--- 禅フレーズ一覧 ---')
        for i, phrase in enumerate(ZEN_PHRASES, 1):
            print(f'{i:2d}: {phrase}')
        sys.exit(0)

    phrase = random.choice(ZEN_PHRASES)
    title = 'OS公式 禅の鐘通知'

    if not args.terminal:
        send_notification(title, phrase)
    print_terminal(title, phrase)

    if not args.sound_off:
        sound_file = find_sound_file()
        if sound_file:
            play_sound(sound_file)
        else:
            print('[警告] 鐘サウンドファイルが見つかりません。')

if __name__ == '__main__':
    main()
