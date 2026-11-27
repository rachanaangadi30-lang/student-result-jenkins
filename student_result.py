def evaluate_result(name, marks):
  total = sum(marks)
  percentage = total / 5
  status = "Pass" if all(m >= 35 for m in marks) else "Fail"
  eligibility = "Eligible" if percentage > 60 else "Ineligible"
  return total, percentage, status


if __name__ == "__main__":
  print(evaluate_result("Sneha", [80, 70, 90, 60, 100]))