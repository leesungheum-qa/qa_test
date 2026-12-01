"""파일 기반 가계부 - 저장/조회 로직 (CSV 파일 사용)."""
import csv
import os
from datetime import datetime

FIELDS = ["date", "type", "category", "amount", "memo"]
TYPES = ("수입", "지출")


def validate_date(value):
    try:
        datetime.strptime(value, "%Y-%m-%d")
    except ValueError:
        raise ValueError("날짜 형식은 YYYY-MM-DD 입니다.")
    return value


def validate_amount(value):
    try:
        amount = int(value)
    except (TypeError, ValueError):
        raise ValueError("금액은 정수로 입력하세요.")
    if amount <= 0:
        raise ValueError("금액은 0보다 커야 합니다.")
    return amount


def load(path):
    """파일에서 거래 목록을 읽는다. 파일이 없으면 빈 목록."""
    if not os.path.exists(path):
        return []
    with open(path, newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    for r in rows:
        r["amount"] = int(r["amount"])
    return rows


def save(path, rows):
    with open(path, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=FIELDS)
        w.writeheader()
        w.writerows(rows)


def add(path, date, type_, category, amount, memo=""):
    if type_ not in TYPES:
        raise ValueError("구분은 '수입' 또는 '지출' 입니다.")
    rows = load(path)
    rows.append({
        "date": validate_date(date),
        "type": type_,
        "category": category.strip() or "기타",
        "amount": validate_amount(amount),
        "memo": memo,
    })
    save(path, rows)
    return len(rows)


def delete(path, index):
    """1부터 시작하는 번호로 삭제한다."""
    rows = load(path)
    if not 1 <= index <= len(rows):
        raise IndexError("해당 번호의 내역이 없습니다.")
    removed = rows.pop(index - 1)
    save(path, rows)
    return removed


def summary(rows):
    income = sum(r["amount"] for r in rows if r["type"] == "수입")
    expense = sum(r["amount"] for r in rows if r["type"] == "지출")
    return {"income": income, "expense": expense, "balance": income - expense}


def by_month(rows, month):
    """month: 'YYYY-MM'"""
    return [r for r in rows if r["date"].startswith(month)]
