def calculate_average_grade(grades):
  if not grades:
    raise ValueError("Список оценок не может быть пустым.")
  for grade in grades:
    if not isinstance(grade, (int, float)):
      raise TypeError("Оценка должна быть числом.")
    if grade < 0 or grade > 100:
      raise ValueError(
          f"Некорректная оценка: {grade}. Допустимый диапазон: от 0 до 100."
      )
  return round(sum(grades) / len(grades), 2)
 
