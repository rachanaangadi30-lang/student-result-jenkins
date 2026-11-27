from student_result import evaluate_result


def test_eligibility():
  assert evaluate_result("Sneha", [80, 70, 90, 60, 100]) == (400, 80.0, "Pass", "Eligible")


def test_ineligibility():
  assert evaluate_result("Karthik", [80, 70, 25, 60, 90]) == (
      325,
      65.0,
      "Fail",
      "Ineligible",
  )