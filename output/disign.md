# 프로젝트 목적

학생의 이름과 점수를 등록하고, 등록된 학생 데이터를 기반으로 다음 기능을 제공하는 프로그램을 설계한다.

- 학생 등록
- 전체 학생 목록 조회
- 전체 학생 평균 점수 계산
- 최고 점수 학생 조회

콘솔 입력이나 `input()`을 사용하지 않고, 함수 호출을 통해 데이터를 전달받는 함수형 API로 구현한다.

## 구현 정책

- 점수 범위: `0.0 이상 100.0 이하`
- 같은 이름의 학생: 중복 등록 불가
- 최고 점수 동점자: 모두 반환
- 데이터 저장: 프로그램 실행 중 메모리에만 저장
- 평균 점수: `float`로 반환하며 별도의 반올림은 수행하지 않음
- 학생 목록 순서: 등록 순서 유지
- 학생 데이터: 변경 불가능한 `dataclass`와 튜플 사용

# 필수 기능 목록

1. 학생 등록
2. 전체 학생 목록 조회
3. 전체 평균 점수 계산
4. 최고 점수 학생 전체 조회
5. 이름과 점수에 대한 유효성 검사
6. 등록 학생이 없는 경우 예외 처리
7. 중복 학생 이름 등록 방지

# 자료구조

```python
from dataclasses import dataclass
from typing import Tuple
```

## 학생 자료구조

```python
@dataclass(frozen=True)
class Student:
    name: str
    score: float
```

`frozen=True`를 사용하여 등록된 학생 정보를 변경할 수 없도록 한다.

## 전체 학생 상태

```python
StudentState = Tuple[Student, ...]
```

학생 상태는 학생 객체의 튜플로 관리한다.

예시:

```python
students: StudentState = (
    Student(name="김민수", score=85.0),
    Student(name="이서연", score=92.5),
)
```

각 함수는 기존 상태를 직접 변경하지 않고, 필요한 경우 새로운 상태를 반환한다.

# 함수 목록과 함수별 역할

| 함수 | 시그니처 | 역할 |
|---|---|---|
| `validate_name` | `validate_name(name: str) -> str` | 학생 이름 검증 및 앞뒤 공백 제거 |
| `validate_score` | `validate_score(score: float) -> float` | 점수 형식과 범위 검증 |
| `register_student` | `register_student(state: StudentState, name: str, score: float) -> StudentState` | 새 학생 등록 |
| `list_students` | `list_students(state: StudentState) -> StudentState` | 전체 학생 목록 반환 |
| `calculate_average` | `calculate_average(state: StudentState) -> float` | 전체 평균 점수 계산 |
| `get_top_students` | `get_top_students(state: StudentState) -> StudentState` | 최고 점수 학생 전체 반환 |

## 예외 클래스

```python
class StudentManagementError(Exception):
    """학생 성적 관리 프로그램의 기본 예외 클래스"""
```

```python
class InvalidStudentNameError(StudentManagementError):
    """학생 이름이 올바르지 않을 때 발생"""
```

```python
class InvalidScoreError(StudentManagementError):
    """점수가 올바르지 않을 때 발생"""
```

```python
class DuplicateStudentError(StudentManagementError):
    """같은 이름의 학생을 중복 등록할 때 발생"""
```

```python
class NoStudentsError(StudentManagementError):
    """등록된 학생이 없을 때 발생"""
```

## 전체 구현 코드

```python
from dataclasses import dataclass
import math
from numbers import Real
from typing import Tuple


@dataclass(frozen=True)
class Student:
    """학생 이름과 점수를 저장하는 불변 데이터 객체."""
    name: str
    score: float


StudentState = Tuple[Student, ...]


class StudentManagementError(Exception):
    """학생 성적 관리 프로그램의 기본 예외 클래스."""


class InvalidStudentNameError(StudentManagementError):
    """학생 이름이 올바르지 않을 때 발생."""


class InvalidScoreError(StudentManagementError):
    """점수가 올바르지 않을 때 발생."""


class DuplicateStudentError(StudentManagementError):
    """같은 이름의 학생을 중복 등록할 때 발생."""


class NoStudentsError(StudentManagementError):
    """등록된 학생이 없을 때 발생."""


def validate_name(name: str) -> str:
    """
    학생 이름을 검증하고 앞뒤 공백을 제거한다.

    Args:
        name: 검증할 학생 이름

    Returns:
        공백이 제거된 학생 이름

    Raises:
        InvalidStudentNameError:
            이름이 문자열이 아니거나 비어 있는 경우
    """
    if not isinstance(name, str):
        raise InvalidStudentNameError("학생 이름은 문자열이어야 합니다.")

    normalized_name = name.strip()

    if not normalized_name:
        raise InvalidStudentNameError("학생 이름은 비어 있을 수 없습니다.")

    return normalized_name


def validate_score(score: float) -> float:
    """
    학생 점수를 검증한다.

    점수는 0 이상 100 이하의 유한한 숫자여야 한다.

    Args:
        score: 검증할 점수

    Returns:
        float으로 변환된 점수

    Raises:
        InvalidScoreError:
            점수가 숫자가 아니거나 범위를 벗어난 경우
    """
    if isinstance(score, bool) or not isinstance(score, Real):
        raise InvalidScoreError("점수는 숫자여야 합니다.")

    normalized_score = float(score)

    if not math.isfinite(normalized_score):
        raise InvalidScoreError("점수는 유한한 숫자여야 합니다.")

    if not 0.0 <= normalized_score <= 100.0:
        raise InvalidScoreError("점수는 0 이상 100 이하이어야 합니다.")

    return normalized_score


def register_student(
    state: StudentState,
    name: str,
    score: float,
) -> StudentState:
    """
    학생을 새로 등록하고 새로운 상태를 반환한다.

    기존 state는 변경하지 않는다.

    Args:
        state: 기존 학생 상태
        name: 등록할 학생 이름
        score: 등록할 학생 점수

    Returns:
        새 학생이 추가된 새로운 학생 상태

    Raises:
        InvalidStudentNameError:
            이름이 올바르지 않은 경우
        InvalidScoreError:
            점수가 올바르지 않은 경우
        DuplicateStudentError:
            같은 이름의 학생이 이미 등록된 경우
    """
    normalized_name = validate_name(name)
    normalized_score = validate_score(score)

    if any(student.name == normalized_name for student in state):
        raise DuplicateStudentError(
            f"'{normalized_name}' 학생은 이미 등록되어 있습니다."
        )

    new_student = Student(
        name=normalized_name,
        score=normalized_score,
    )

    return state + (new_student,)


def list_students(state: StudentState) -> StudentState:
    """
    전체 학생 목록을 반환한다.

    빈 목록인 경우 빈 튜플을 반환한다.
    호출자는 반환된 튜플을 통해 학생 목록을 확인할 수 있다.

    Args:
        state: 현재 학생 상태

    Returns:
        등록 순서가 유지된 학생 튜플
    """
    return tuple(state)


def calculate_average(state: StudentState) -> float:
    """
    전체 학생의 평균 점수를 계산한다.

    Args:
        state: 현재 학생 상태

    Returns:
        전체 학생 평균 점수

    Raises:
        NoStudentsError:
            등록된 학생이 없는 경우
    """
    if not state:
        raise NoStudentsError(
            "등록된 학생이 없어 평균 점수를 계산할 수 없습니다."
        )

    total_score = sum(student.score for student in state)
    return total_score / len(state)


def get_top_students(state: StudentState) -> StudentState:
    """
    최고 점수를 받은 학생을 모두 반환한다.

    최고 점수가 같은 학생이 여러 명이면 모두 반환한다.

    Args:
        state: 현재 학생 상태

    Returns:
        최고 점수 학생들의 튜플

    Raises:
        NoStudentsError:
            등록된 학생이 없는 경우
    """
    if not state:
        raise NoStudentsError(
            "등록된 학생이 없어 최고 점수 학생을 조회할 수 없습니다."
        )

    top_score = max(student.score for student in state)

    return tuple(
        student
        for student in state
        if student.score == top_score
    )
```

## 사용 예시

```python
students: StudentState = ()

students = register_student(students, "김민수", 85)
students = register_student(students, "이서연", 95.5)
students = register_student(students, "박지훈", 95.5)

all_students = list_students(students)
average_score = calculate_average(students)
top_students = get_top_students(students)

print(all_students)
# (
#     Student(name='김민수', score=85.0),
#     Student(name='이서연', score=95.5),
#     Student(name='박지훈', score=95.5)
# )

print(average_score)
# 92.0

print(top_students)
# (
#     Student(name='이서연', score=95.5),
#     Student(name='박지훈', score=95.5)
# )
```

## 예외 처리 예시

```python
try:
    students = register_student(students, "", 80)
except InvalidStudentNameError as error:
    print(error)
```

```python
try:
    students = register_student(students, "최유진", 120)
except InvalidScoreError as error:
    print(error)
```

```python
try:
    students = register_student(students, "김민수", 90)
except DuplicateStudentError as error:
    print(error)
```

```python
try:
    calculate_average(())
except NoStudentsError as error:
    print(error)
```

# 프로그램 흐름

## 학생 등록 흐름

```text
상태(state)와 이름, 점수를 함수에 전달
        ↓
학생 이름 검증
        ↓
학생 점수 검증
        ↓
동일한 이름 존재 여부 확인
        ↓
새 Student 객체 생성
        ↓
기존 상태에 학생을 추가한 새로운 상태 반환
```

## 전체 학생 목록 조회 흐름

```text
현재 상태를 list_students 함수에 전달
        ↓
등록 순서가 유지된 학생 튜플 반환
        ↓
호출자가 이름과 점수를 출력하거나 활용
```

## 평균 점수 계산 흐름

```text
현재 상태를 calculate_average 함수에 전달
        ↓
학생이 없는지 확인
        ↓
모든 점수 합계 계산
        ↓
학생 수로 나누기
        ↓
평균 점수 반환
```

## 최고 점수 학생 조회 흐름

```text
현재 상태를 get_top_students 함수에 전달
        ↓
학생이 없는지 확인
        ↓
최고 점수 계산
        ↓
최고 점수와 같은 학생을 모두 필터링
        ↓
최고 점수 학생 튜플 반환
```

## 함수형 상태 관리 방식

각 등록 함수는 기존 상태를 변경하지 않는다.

```python
state_1: StudentState = ()

state_2 = register_student(state_1, "김민수", 80)

# state_1은 여전히 빈 튜플
# state_2에만 김민수 정보가 포함됨
```

따라서 상태 변경을 추적하기 쉽고, 테스트 작성과 오류 분석이 용이하다.

# 예외 처리 요구사항

| 상황 | 발생 예외 | 처리 내용 |
|---|---|---|
| 이름이 문자열이 아님 | `InvalidStudentNameError` | 이름은 문자열이어야 한다는 메시지 반환 |
| 이름이 비어 있음 | `InvalidStudentNameError` | 빈 이름 등록 거부 |
| 점수가 숫자가 아님 | `InvalidScoreError` | 숫자 점수만 허용 |
| 점수가 `NaN`, 무한대임 | `InvalidScoreError` | 유한한 숫자만 허용 |
| 점수가 0 미만 또는 100 초과 | `InvalidScoreError` | 허용 범위 위반 안내 |
| 같은 이름이 이미 존재함 | `DuplicateStudentError` | 중복 등록 거부 |
| 학생이 없는 상태에서 평균 계산 | `NoStudentsError` | 평균 계산 불가 안내 |
| 학생이 없는 상태에서 최고 점수 조회 | `NoStudentsError` | 최고 점수 학생 없음 안내 |

전체 오류를 한 번에 처리하려면 다음과 같이 사용할 수 있다.

```python
try:
    students = register_student(students, "홍길동", 88)
    average = calculate_average(students)
    top_students = get_top_students(students)

except StudentManagementError as error:
    print(f"처리할 수 없습니다: {error}")
```

이 설계는 입력 대기나 전역 상태를 사용하지 않으며, 모든 데이터는 함수의 인자와 반환값을 통해 전달된다.