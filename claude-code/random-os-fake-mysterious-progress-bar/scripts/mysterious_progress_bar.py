import sys
import time
import random
import argparse
from typing import List

MYSTERIOUS_TITLES = [
    "宇宙コード解析率",
    "不明なプロセス進行中",
    "今日の集中力充填中",
    "システム謎処理中",
    "量子バグ検出率",
    "次元同期化進捗",
    "未知のアルゴリズム展開中",
    "仮想記憶体拡張率",
    "OS公式秘密処理",
    "AI自己進化率"
]

MYSTERIOUS_MESSAGES = [
    "プロセスを特定できません",
    "進捗内容は非公開です",
    "この処理は監査できません",
    "詳細は不明です",
    "何も起きていません",
    "進捗率は推定値です"
]

BAR_LENGTH = 20


def random_title() -> str:
    return random.choice(MYSTERIOUS_TITLES)

def random_message() -> str:
    return random.choice(MYSTERIOUS_MESSAGES)

def random_progress() -> int:
    return random.randint(10, 100)

def make_bar(progress: int) -> str:
    filled = int(BAR_LENGTH * progress / 100)
    empty = BAR_LENGTH - filled
    return '[' + '=' * filled + '>' + ' ' * (empty - 1 if empty > 0 else 0) + ']' if progress < 100 else '[' + '=' * BAR_LENGTH + ']'

def print_progress(title: str, progress: int):
    bar = make_bar(progress)
    sys.stdout.write(f'\r[ {title} ]: {progress}% {bar}')
    sys.stdout.flush()
    if progress == 100:
        sys.stdout.write('\n')

def mysterious_progress_bar(duration: float = 5.0, steps: int = 25):
    title = random_title()
    progress_points = sorted(random.sample(range(10, 100), steps-2)) + [100]
    progress_points = [random.randint(1, 9)] + progress_points
    last_progress = 0
    for idx, p in enumerate(progress_points):
        if p <= last_progress:
            p = last_progress + 1
        if p > 100:
            p = 100
        print_progress(title, p)
        time.sleep(duration / steps)
        last_progress = p
    # 100%時のランダムメッセージ
    msg = random_message()
    sys.stdout.write(f'\n[ {title} 完了 ]: {msg}\n')
    sys.stdout.flush()

def list_titles():
    print("利用可能な進捗バータイトル:")
    for t in MYSTERIOUS_TITLES:
        print(f"- {t}")

def list_messages():
    print("利用可能な完了メッセージ:")
    for m in MYSTERIOUS_MESSAGES:
        print(f"- {m}")

def main():
    parser = argparse.ArgumentParser(description='謎のOS公式・進捗バーを表示します')
    subparsers = parser.add_subparsers(dest='command')

    parser_run = subparsers.add_parser('run', help='ランダム進捗バーを表示')
    parser_run.add_argument('--duration', type=float, default=5.0, help='進捗バーの表示時間(秒)')
    parser_run.add_argument('--steps', type=int, default=25, help='進捗バーのステップ数')

    parser_titles = subparsers.add_parser('titles', help='利用可能な進捗バータイトル一覧')
    parser_messages = subparsers.add_parser('messages', help='利用可能な完了メッセージ一覧')

    args = parser.parse_args()
    if args.command == 'run' or args.command is None:
        try:
            mysterious_progress_bar(duration=getattr(args, 'duration', 5.0), steps=getattr(args, 'steps', 25))
        except KeyboardInterrupt:
            sys.stdout.write('\n[ 中断されました ]\n')
    elif args.command == 'titles':
        list_titles()
    elif args.command == 'messages':
        list_messages()
    else:
        parser.print_help()

if __name__ == '__main__':
    main()
