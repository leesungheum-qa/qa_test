# 성적 계산기 (py-read-check)

동료평가 요청 시 **파이썬 코드를 읽어오는지** 확인하기 위한 QA 테스트용 저장소입니다.

## 기능
- 과목별 점수를 입력받아 평균 · 최고점 · 최저점을 계산합니다.
- 평균 점수로 학점(A~F)을 매깁니다.
- 점수 범위(0~100)를 벗어나면 `ValueError`를 발생시킵니다.

## 파일 구성
| 파일 | 설명 |
|---|---|
| `main.py` | 실행 진입점. 예시 점수로 결과를 출력 |
| `score_app/calculator.py` | 평균 · 최고점 · 최저점 계산 |
| `score_app/grade.py` | 학점 변환 규칙 |
| `tests/test_calculator.py` | 단위 테스트 |

## 실행
```bash
python main.py
python -m pytest tests
```

## 실행 결과 (예시 점수 기준)
```
평균: 84.2 / 최고: 98 (국어) / 최저: 67 (과학) / 학점: B
```

## 코드 확인용 표식
코드를 실제로 읽었는지 확인할 수 있도록 아래 값이 코드 안에만 들어 있습니다.
- `calculator.py`의 상수 `ROUND_DIGITS = 1`
- `grade.py`의 학점 경계 `GRADE_CUTS` (A 90 / B 80 / C 70 / D 60)
