
import unittest
import tkinter as tk
# ایمپورت کردن کلاس از فایل اصلی
from PProject import Calculator 

class TestCalculator(unittest.TestCase):
     def setUp(self):
          self.calc = Calculator()
          self.calc.withdraw()  # پنجره رو مخفی میکنه تا هنگام تست باز نشه
          self.calc.result_var.set("") # صفحه رو خالی میکنه
    