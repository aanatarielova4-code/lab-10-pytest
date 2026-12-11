import pytest
from student_grades import calculate_average_grade


def test_calculate_average_valid():
  assert calculate_average_grade([80, 90, 100]) == 90.0
  assert calculate_average_grade([75, 82, 91]) == 82.67


def test_calculate_average_single_grade():
  assert calculate_average_grade([100]) == 100.0


def test_calculate_average_empty_list():
  with pytest.raises(ValueError, match="Список оценок не может быть пустым"):
    calculate_average_grade([])


def test_calculate_average_negative_grade():
  with pytest.raises(ValueError, match="Некорректная оценка"):
    calculate_average_grade([85, -5, 90])


def test_calculate_average_grade_over_100():
  with pytest.raises(ValueError, match="Некорректная оценка"):
    calculate_average_grade([95, 105, 88])
