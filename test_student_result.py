from student_result import evaluate_result


def test_pass():
  assert evaluate_result("Sneha", [80, 70, 90, 60, 100]) == (400, 80.0, "Pass")


def test_fail():
  assert evaluate_result("Karthik", [80, 70, 25, 60, 90]) == (
      325,
      65.0,
      "Fail",
  )