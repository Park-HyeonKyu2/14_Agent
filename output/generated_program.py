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
    """학생 점수가 올바르지 않을 때 발생."""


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
    학생 점수를 검증하고 float으로 변환한다.

    점수는 0 이상 100 이하의 유한한 숫자여야 한다.

    Args:
        score: 검증할 학생 점수

    Returns:
        검증된 실수형 점수

    Raises:
        InvalidScoreError:
            점수가 숫자가 아니거나 유효 범위를 벗어난 경우
    """
    if isinstance(score, bool) or not isinstance(score, Real):
        raise InvalidScoreError("점수는 숫자여야 합니다.")

    try:
        normalized_score = float(score)
    except (OverflowError, TypeError, ValueError) as error:
        raise InvalidScoreError("점수는 변환 가능한 숫자여야 합니다.") from error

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
    학생을 등록하고 새로운 학생 상태를 반환한다.

    기존 상태는 변경하지 않는다.
    학생 이름은 중복 등록할 수 없다.

    Args:
        state: 기존 학생 상태
        name: 등록할 학생 이름
        score: 등록할 학생 점수

    Returns:
        새 학생이 추가된 학생 상태

    Raises:
        InvalidStudentNameError:
            학생 이름이 올바르지 않은 경우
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
    전체 학생 목록을 등록 순서대로 반환한다.

    Args:
        state: 현재 학생 상태

    Returns:
        전체 학생 목록

    Raises:
        NoStudentsError:
            등록된 학생이 없는 경우
    """
    if not state:
        raise NoStudentsError(
            "등록된 학생이 없어 목록을 조회할 수 없습니다."
        )

    return tuple(state)


def calculate_average(state: StudentState) -> float:
    """
    전체 학생의 평균 점수를 계산한다.

    Args:
        state: 현재 학생 상태

    Returns:
        전체 학생의 평균 점수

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
    최고 점수 학생을 모두 반환한다.

    최고 점수가 같은 학생이 여러 명이면 모두 반환하며,
    등록 순서를 유지한다.

    Args:
        state: 현재 학생 상태

    Returns:
        최고 점수 학생 목록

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