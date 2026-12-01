
import unittest
import tkinter as tk
# ایمپورت کردن کلاس از فایل اصلی
from PProject import Calculator 

class TestCalculator(unittest.TestCase):
     def setUp(self):
          self.calc = Calculator()
          self.calc.withdraw()  # پنجره رو مخفی میکنه تا هنگام تست باز نشه
          self.calc.result_var.set("") # صفحه رو خالی میکنه
    
     def test_addition(self):
            """تست عملکرد جمع"""
            self.calc.add_num(1)
            self.calc.add_op("+")
            self.calc.add_num(2)
            self.calc.calculate()
            self.assertEqual(self.calc.result_var.get(), "3")
            
     def test_clear(self):
         """تست عملکرد پاک کردن"""
         self.calc.add_num(5)
         self.calc.clear()
         # چون توی کد اصلی، دستور clear مقدار رو 0 میکنه، انتظار داریم 0 بشه
         self.assertEqual(self.calc.result_var.get(), "0") 
         
            