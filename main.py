"""파일 기반 가계부 콘솔 프로그램."""
import sys

import ledger

DATA_FILE = "ledger.csv"

MENU = """
===== 가계부 =====
1. 내역 추가
2. 전체 조회
3. 월별 조회
4. 내역 삭제
5. 요약 보기
0. 종료
"""


def show(rows):
    if not rows:
        print("내역이 없습니다.")
        return
    for i, r in enumerate(rows, 1):
        print(f"{i:>3}. {r['date']} [{r['type']}] {r['category']} "
              f"{r['amount']:,}원 {r['memo']}")


def main():
    while True:
        print(MENU)
        choice = input("선택: ").strip()
        try:
            if choice == "1":
                date = input("날짜(YYYY-MM-DD): ").strip()
                type_ = input("구분(수입/지출): ").strip()
                category = input("분류: ")
                amount = input("금액: ").strip()
                memo = input("메모: ")
                n = ledger.add(DATA_FILE, date, type_, category, amount, memo)
                print(f"저장되었습니다. (총 {n}건)")
            elif choice == "2":
                show(ledger.load(DATA_FILE))
            elif choice == "3":
                month = input("조회할 월(YYYY-MM): ").strip()
                show(ledger.by_month(ledger.load(DATA_FILE), month))
            elif choice == "4":
                idx = int(input("삭제할 번호: "))
                removed = ledger.delete(DATA_FILE, idx)
                print(f"삭제되었습니다: {removed['date']} {removed['category']}")
            elif choice == "5":
                s = ledger.summary(ledger.load(DATA_FILE))
                print(f"수입 {s['income']:,}원 / 지출 {s['expense']:,}원 / "
                      f"잔액 {s['balance']:,}원")
            elif choice == "0":
                print("종료합니다.")
                return 0
            else:
                print("0~5 중에서 선택하세요.")
        except (ValueError, IndexError) as e:
            print(f"입력 오류: {e}")


if __name__ == "__main__":
    sys.exit(main())
