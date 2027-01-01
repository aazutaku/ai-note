import argparse
import random
import sys
import time
from datetime import datetime

# 通知テンプレートとパーツ
TEMPLATES = [
    "[OS Official Notice] {procedure} 提出が必要です。提出期限: {deadline}",
    "[System Bureau Alert] {event} 担当者: {department}",
    "[Official Procedure] {document} への{action}が未完了です。至急ご対応ください",
    "[OS Notification] {weird_task}が開始されました",
    "[Procedure Alert] 不明な書類「{mystery_form}」の提出依頼が届きました",
    "[Bureaucratic System] {procedure} の進捗確認が必要です。担当部署: {department}",
    "[Notice] {event} 期限: {deadline}",
    "[Official Alert] {document} の{action}が必要です。",
    "[System Notice] {weird_task} の承認待ちです",
    "[Bureaucracy] {mystery_form} の発行申請が受付されました。"
]

PROCEDURES = [
    "第47号様式の",
    "仮想住民登録証の",
    "申請書A-99の",
    "電子印鑑証明書の",
    "業務継続計画書の",
    "再発行依頼書の",
    "委任状B-12の",
    "統合管理台帳の",
    "不明な様式X-3の",
    "超過勤務申請の"
]

DEADLINES = [
    "本日中",
    "48時間以内",
    "今週末まで",
    "次回メンテナンス前",
    "2024年7月1日",
    "至急",
    "明日17時まで",
    "次回会議前",
    "未定(要確認)",
    "システム再起動前"
]

EVENTS = [
    "謎の承認フローが発動しました。",
    "仮想審査会が招集されました。",
    "電子押印プロセスが開始されました。",
    "不明な手続きが追加されました。",
    "管理部門による再審査が必要です。",
    "申請内容が自動転送されました。",
    "書類の再提出が要求されました。",
    "新規承認ルートが設定されました。",
    "担当者不明の申請が検出されました。",
    "様式番号の再割り当てが実施されました。"
]

DEPARTMENTS = [
    "第三審査部門",
    "仮想手続き管理室",
    "電子承認課",
    "総合申請センター",
    "不明部署",
    "特別対応班",
    "様式管理委員会",
    "再提出監査部",
    "業務継続推進室",
    "秘密文書室"
]

DOCUMENTS = [
    "申請書A-99",
    "様式Z-α",
    "電子印鑑証明書",
    "再発行依頼書",
    "仮想住民登録証",
    "委任状B-12",
    "統合管理台帳",
    "不明な様式X-3",
    "業務継続計画書",
    "超過勤務申請"
]

ACTIONS = [
    "捺印",
    "署名",
    "電子承認",
    "再提出",
    "押印",
    "確認",
    "訂正",
    "差し戻し",
    "回覧",
    "添付"
]

WEIRD_TASKS = [
    "仮想住民登録証の再発行手続き",
    "電子印鑑証明書の自動更新",
    "様式Z-αの暗号化",
    "不明な申請の転送処理",
    "委任状B-12の電子押印",
    "統合管理台帳の再構成",
    "業務継続計画書の一括承認",
    "申請書A-99の差し戻し",
    "再発行依頼書の仮登録",
    "様式X-3の削除申請"
]

MYSTERY_FORMS = [
    "様式Z-α",
    "様式X-3",
    "様式B-99",
    "様式Q-Ω",
    "様式P-π",
    "様式R-δ",
    "様式T-λ",
    "様式G-θ",
    "様式L-μ",
    "様式S-σ"
]

def generate_notice():
    template = random.choice(TEMPLATES)
    notice = template.format(
        procedure=random.choice(PROCEDURES),
        deadline=random.choice(DEADLINES),
        event=random.choice(EVENTS),
        department=random.choice(DEPARTMENTS),
        document=random.choice(DOCUMENTS),
        action=random.choice(ACTIONS),
        weird_task=random.choice(WEIRD_TASKS),
        mystery_form=random.choice(MYSTERY_FORMS)
    )
    return notice

def print_notice():
    notice = generate_notice()
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    print(f"[{timestamp}] {notice}")

# CLI サブコマンド

def list_notices(n=5):
    for _ in range(n):
        print_notice()
        time.sleep(0.2)

def summary():
    print("このSkillは、現実離れした“お役所手続き通知”をランダム生成し、ターミナルに表示します。通知内容は完全に架空で、毎回異なるジョークとなります。用途: 気分転換、チームのアイスブレイク等。\n")
    print("主な通知例:")
    list_notices(3)

def main():
    parser = argparse.ArgumentParser(description="Random OS Fake Bureaucratic Procedure Alert")
    subparsers = parser.add_subparsers(dest="command")

    # log (デフォルト): 1件通知
    parser_log = subparsers.add_parser('log', help='ランダム通知を1件表示')
    parser_log.add_argument('-n', '--number', type=int, default=1, help='通知件数')

    # list: 複数通知
    parser_list = subparsers.add_parser('list', help='ランダム通知を複数表示')
    parser_list.add_argument('-n', '--number', type=int, default=5, help='通知件数')

    # summary: 概要と例
    parser_summary = subparsers.add_parser('summary', help='Skill概要と通知例を表示')

    args = parser.parse_args()
    if args.command == 'log' or args.command is None:
        n = getattr(args, 'number', 1)
        for _ in range(n):
            print_notice()
    elif args.command == 'list':
        n = getattr(args, 'number', 5)
        list_notices(n)
    elif args.command == 'summary':
        summary()
    else:
        parser.print_help()

if __name__ == '__main__':
    main()
