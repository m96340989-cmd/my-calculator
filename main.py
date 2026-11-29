from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.gridlayout import GridLayout
from kivy.uix.button import Button
from kivy.uix.textinput import TextInput
from kivy.core.window import Window
import ast
import operator

class CalculatorApp(App):

    def build(self):
        Window.clearcolor = (0.12, 0.12, 0.16, 1)

        main = BoxLayout(
            orientation="vertical",
            padding=10,
            spacing=10
        )

        self.display = TextInput(
            text="",
            font_size=40,
            readonly=True,
            halign="right",
            size_hint=(1, 0.25)
        )

        main.add_widget(self.display)

        buttons = [
            ["7", "8", "9", "/"],
            ["4", "5", "6", "*"],
            ["1", "2", "3", "-"],
            ["C", "0", "=", "+"]
        ]

        grid = GridLayout(cols=4, spacing=6)

        for row in buttons:
            for text in row:
                btn = Button(text=text, font_size=30)
                btn.bind(on_press=self.press)
                grid.add_widget(btn)

        main.add_widget(grid)
        return main

    def calculate(self, expression):
        operators = {
            ast.Add: operator.add,
            ast.Sub: operator.sub,
            ast.Mult: operator.mul,
            ast.Div: operator.truediv
        }

        def evaluate(node):
            if isinstance(node, ast.Expression):
                return evaluate(node.body)

            if isinstance(node, ast.Constant):
                if type(node.value) in (int, float):
                    return node.value

            if isinstance(node, ast.BinOp):
                op = operators.get(type(node.op))
                if op:
                    return op(evaluate(node.left), evaluate(node.right))

            raise ValueError("Invalid expression")

        return evaluate(ast.parse(expression, mode="eval"))

    def press(self, instance):
        value = instance.text

        if value == "C":
            self.display.text = ""

        elif value == "=":
            try:
                self.display.text = str(
                    self.calculate(self.display.text)
                )
            except Exception:
                self.display.text = "Error"

        else:
            if self.display.text == "Error":
                self.display.text = ""

            self.display.text += value


if __name__ == "__main__":
    CalculatorApp().run()
