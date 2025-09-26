import tkinter as tk


class CalculatorApp(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Простой Калькулятор")
        self.first_operand = ""
        self.second_operand = ""
        self.operation = ""
        self.result_shown = False

        # Поле ввода чисел
        self.entry = tk.Entry(self)
        self.entry.grid(row=0, columnspan=4, sticky="nsew")

        # Кнопки операций
        buttons = [
            ("+", lambda x="+": self.set_operation(x)),
            ("-", lambda x="-": self.set_operation(x)),
            ("*", lambda x="*": self.set_operation(x)),
            ("/", lambda x="/": self.set_operation(x))
        ]

        for i, button in enumerate(buttons):
            btn = tk.Button(self, text=button[0], command=button[1])
            btn.grid(row=i + 1, column=3)

        # Числовые кнопки
        numbers = ["7", "8", "9",
                   "4", "5", "6",
                   "1", "2", "3",
                   "0"]

        row = 1
        col = 0
        for num in numbers:
            btn = tk.Button(self, text=num, command=lambda n=num: self.add_number(n))
            btn.grid(row=row, column=col)
            col += 1
            if col > 2:
                col = 0
                row += 1

        # Кнопка "=" для вывода результата
        equal_btn = tk.Button(self, text="=", command=self.show_result)
        equal_btn.grid(row=len(numbers) // 3 + 1, column=2)

    def set_operation(self, op):
        """ Устанавливает операцию """
        if self.first_operand == "":
            self.first_operand = self.entry.get()
            self.entry.delete(0, 'end')
        self.operation = op

    def show_result(self):
        """ Показывает результат операции """
        second_operand = self.entry.get()
        if self.first_operand and second_operand:
            first_num = float(self.first_operand)
            second_num = float(second_operand)
            try:
                if self.operation == "+":
                    result = first_num + second_num
                elif self.operation == "-":
                    result = first_num - second_num
                elif self.operation == "*":
                    result = first_num * second_num
                elif self.operation == "/" and second_num != 0:
                    result = first_num / second_num
                else:
                    result = "Ошибка!"

                self.entry.delete(0, 'end')
                self.entry.insert(0, str(result))
                self.first_operand = ""  # Очищаем первое число после показа результата
                self.operation = ""
                self.result_shown = True
            except ZeroDivisionError:
                self.entry.delete(0, 'end')
                self.entry.insert(0, "Ошибка: Деление на ноль!")
            except ValueError:
                self.entry.delete(0, 'end')
                self.entry.insert(0, "Ошибка вычисления.")

    def add_number(self, number):
        """ Добавляет цифру в строку ввода """
        if self.result_shown:
            self.entry.delete(0, 'end')  # Если результат показан, очищаем поле
            self.result_shown = False
        current_value = self.entry.get()
        new_value = f"{current_value}{number}"
        self.entry.delete(0, 'end')
        self.entry.insert(0, new_value)


if __name__ == "__main__":
    app = CalculatorApp()
    app.mainloop()