import tkinter as tk
class Calculator(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Calculator")
        self.geometry("450x600")
        self.result_var = tk.StringVar(value="0")
        #maryam,atena,haniyeh,reyhane
        name_label = tk.Label(
           self,
           text="Maryam Rostami & Atena",
           font=("Arial", 16, "bold"),
           fg="navy"
            )
        name_label.pack(pady=(12, 0))
        
        display = tk.Entry(self, textvariable=self.result_var, font=("Arial", 36), justify="right", bd=10, relief="sunken", bg="black", fg="white")
        display.pack(fill="both", padx=20, pady=20, ipady=15)
        frame = tk.Frame(self)
        frame.pack(fill="both", expand=True, padx=20, pady=20)
                
     # اصلاح گرید: دکمه 0 در ستون 0 با colspan=2 و دکمه نقطه در ستون 2
     buttons = [
         ("C", 0, 0, self.clear), ("<-", 0, 1, self.backspace), ("+/-", 0, 2, self.negate), ("/", 0, 3, lambda: self.add_op("/")),
         ("7", 1, 0, lambda: self.add_num(7)), ("8", 1, 1, lambda: self.add_num(8)), ("9", 1, 2, lambda: self.add_num(9)), ("*", 1, 3, lambda: self.add_op("*")),
         ("4", 2, 0, lambda: self.add_num(4)), ("5", 2, 1, lambda: self.add_num(5)), ("6", 2, 2, lambda: self.add_num(6)), ("-", 2, 3, lambda: self.add_op("-")),
         ("1", 3, 0, lambda: self.add_num(1)), ("2", 3, 1, lambda: self.add_num(2)), ("3", 3, 2, lambda: self.add_num(3)), ("+", 3, 3, lambda: self.add_op("+")),
         ("0", 4, 0, lambda: self.add_num(0), 2), (".", 4, 2, lambda: self.add_num(".")), ("=", 4, 3, self.calculate),
     ]
    
    for btn in buttons:
                 if len(btn) == 4:
                     text, row, col, cmd = btn
                     colspan = 1
                 else:
                     text, row, col, cmd, colspan = btn
                     color = "red" if text == "C" else "orange" if text == "=" else "gray" if text in ["/", "*", "-", "+"] else "lightgray"
                     
                     tk.Button(frame, text=text, font=("Arial", 20, "bold"), bg=color, fg="black" if color == "lightgray" else "white", command=cmd, height=2, width=4 if text != "0" else 9).grid(row=row, column=col, columnspan=colspan, padx=2, pady=2, sticky="nsew")
    
    for i in range(5):
                frame.rowconfigure(i, weight=1)
    for i in range(4):
                frame.columnconfigure(i, weight=1)
                
    def add_num(self, num):
        current = self.result_var.get()
        # اصلاح: اگر صفحه خالی یا خطا بود، پاک شود
        if current in ["0", "Error", ""]:
                            current = ""
        self.result_var.set(current + str(num))
        
    def add_op(self, op):
                current = self.result_var.get()
                if current == "Error":
                    current = ""
                self.result_var.set(current + op)
                    
    def calculate(self):
        try:
                 # اصلاح: اگر عبارت خالی بود، خطا ندهد
                if not self.result_var.get():
                     return
                result = eval(self.result_var.get())
                 # اصلاح: اگر عدد اعشاری بود، صفرهای اضافی حذف شوند
                if isinstance(result, float) and result.is_integer():
                     result = int(result)
               self.result_var.set(str(result))
        except:
    self.result_var.set("Error")
    
    def clear(self):
        self.result_var.set("0")
        
    def backspace(self):
        current = self.result_var.get()
        if current and current != "Error":
            self.result_var.set(current[:-1] or "0")
                            
    def negate(self):
         current = self.result_var.get()
         if current and current != "Error" and current != "0":
             if current[0] == "-":
                 self.result_var.set(current[1:])
            else:
                self.result_var.set("-" + current)
                
    if __name__ == "__main__":
       app = Calculator()
       app.mainloop()  