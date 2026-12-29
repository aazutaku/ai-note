import random
import argparse
import sys
import os
import datetime
import json
from pathlib import Path

HISTORY_FILE = Path.home() / '.random_os_fake_ancient_patch_history.json'

OS_NAMES = [
    'BabylonianOS v0.2.1',
    'PharaohUX 1.0',
    'ImperiumDOS 300BC',
    'Oracle Solaris (Delphi Edition)',
    'HeianLinux 794',
    'VikingOS Norse-Alpha',
    'MayanKernel Xbalanque',
    'AtlantisOS LostRelease',
    'QinShiHuang Unix',
    'CelticBSD 1.2'
]

PATCH_TITLES = [
    '紀元前200年のセキュリティパッチ適用完了',
    '『呪術的メモリリーク修正』をシステムに導入しました',
    'ファラオの呪いバグ修正パッチ適用',
    '青銅器時代の脆弱性を修正',
    'ピラミッド内のプロセス暴走問題を修正',
    'ドルイドの暗号化アルゴリズム更新',
    '古代ギリシャの論理バグ修正',
    'アトランティス崩壊バグ修正',
    '万里の長城ファイアウォール強化',
    'マヤ暦バッファオーバーフロー修正'
]

PATCH_CONTENTS = [
    '青銅器時代の脆弱性を修正しました',
    '呪術的メモリリークを封印しました',
    'ピラミッド管理者権限の暴走を抑止',
    '祭壇プロセスのクラッシュを防止',
    '神託APIの応答速度を改善',
    'ドルイド暗号の安全性を向上',
    '奴隷プロセスのデッドロック解消',
    '古代ギリシャ式メモリ管理を最適化',
    'アトランティス沈没ループを修正',
    'マヤ暦の閏日バグを修正'
]

IMPACT_AREAS = [
    '呪術的メモリリーク',
    '管理者権限',
    '祭壇プロセス',
    '神託API',
    '暗号化アルゴリズム',
    '奴隷プロセス',
    'ピラミッド内プロセス',
    'ファイアウォール',
    '暦システム',
    '古代ネットワーク'
]

def random_patch():
    os_name = random.choice(OS_NAMES)
    title = random.choice(PATCH_TITLES)
    content = random.choice(PATCH_CONTENTS)
    impact = random.choice(IMPACT_AREAS)
    now = datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    patch = {
        'os': os_name,
        'title': title,
        'content': content,
        'impact': impact,
        'datetime': now
    }
    return patch

def print_patch(patch):
    print(f"[Patch Notice] OS: {patch['os']}")
    print(f"- Patch: {patch['title']}")
    print(f"- 内容: {patch['content']}")
    print(f"- 影響範囲: {patch['impact']}")
    print(f"- 適用日時: {patch['datetime']}")


def save_history(patch):
    try:
        if HISTORY_FILE.exists():
            with open(HISTORY_FILE, 'r', encoding='utf-8') as f:
                history = json.load(f)
        else:
            history = []
    except Exception:
        history = []
    history.append(patch)
    try:
        with open(HISTORY_FILE, 'w', encoding='utf-8') as f:
            json.dump(history, f, ensure_ascii=False, indent=2)
    except Exception as e:
        print(f"[WARN] 履歴保存に失敗しました: {e}", file=sys.stderr)


def load_history():
    if not HISTORY_FILE.exists():
        return []
    try:
        with open(HISTORY_FILE, 'r', encoding='utf-8') as f:
            return json.load(f)
    except Exception:
        return []

def list_history():
    history = load_history()
    if not history:
        print("履歴はありません。")
        return
    for i, patch in enumerate(history[-10:], 1):
        print(f"[{i}] {patch['datetime']} - {patch['os']} - {patch['title']}")


def show_summary():
    history = load_history()
    print(f"通知履歴数: {len(history)}")
    if history:
        last = history[-1]
        print("最新通知:")
        print_patch(last)


def clear_history():
    if HISTORY_FILE.exists():
        try:
            HISTORY_FILE.unlink()
            print("履歴をクリアしました。")
        except Exception as e:
            print(f"[WARN] 履歴クリアに失敗: {e}", file=sys.stderr)
    else:
        print("履歴ファイルは存在しません。")


def main():
    parser = argparse.ArgumentParser(description='Random OS Fake Ancient Patch Notifier')
    subparsers = parser.add_subparsers(dest='command')

    parser_log = subparsers.add_parser('log', help='ランダムな古代パッチ通知を生成し表示')
    parser_list = subparsers.add_parser('list', help='過去の通知履歴を一覧表示')
    parser_summary = subparsers.add_parser('summary', help='通知履歴の概要を表示')
    parser_clear = subparsers.add_parser('clear', help='履歴をクリア')

    args = parser.parse_args()
    if args.command == 'log' or args.command is None:
        patch = random_patch()
        print_patch(patch)
        save_history(patch)
    elif args.command == 'list':
        list_history()
    elif args.command == 'summary':
        show_summary()
    elif args.command == 'clear':
        clear_history()
    else:
        parser.print_help()

if __name__ == '__main__':
    main()
