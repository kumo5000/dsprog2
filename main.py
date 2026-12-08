import math
from dataclasses import field

import flet as ft


@ft.control
class CalcButton(ft.Button):
    expand: int = field(default_factory=lambda: 1)
    height: int = field(default_factory=lambda: 54)


@ft.control
class DigitButton(CalcButton):
    bgcolor: ft.Colors = ft.Colors.WHITE_24
    color: ft.Colors = ft.Colors.WHITE


@ft.control
class ActionButton(CalcButton):
    bgcolor: ft.Colors = ft.Colors.ORANGE
    color: ft.Colors = ft.Colors.WHITE


@ft.control
class ExtraActionButton(CalcButton):
    bgcolor: ft.Colors = ft.Colors.BLUE_GREY_100
    color: ft.Colors = ft.Colors.BLACK


# 追加機能のボタンは、種類ごとに色を分けて見やすくする
@ft.control
class TaxButton(CalcButton):
    # 税金関係（源泉税・税額）は緑
    bgcolor: ft.Colors = ft.Colors.GREEN
    color: ft.Colors = ft.Colors.WHITE


@ft.control
class DiscountButton(CalcButton):
    # 割引は紫
    bgcolor: ft.Colors = ft.Colors.PURPLE
    color: ft.Colors = ft.Colors.WHITE


@ft.control
class MemoryButton(CalcButton):
    # メモリー（前回・前々回）は青
    bgcolor: ft.Colors = ft.Colors.INDIGO
    color: ft.Colors = ft.Colors.WHITE


@ft.control
class CalcApp(ft.Container):
    def init(self):
        self.reset()
        self.history = []  # 計算結果のメモリー（新しい順に、最大2つまで覚える）
        self.width = 430
        self.bgcolor = ft.Colors.BLACK
        self.border_radius = ft.BorderRadius.all(20)
        self.padding = 20
        self.result = ft.Text(value="0", size=36, color=ft.Colors.WHITE)
        self.content = ft.Column(
            spacing=8,
            controls=[
                ft.Row(controls=[self.result], alignment=ft.MainAxisAlignment.END),
                # 追加した5個のボタン
                ft.Row(
                    spacing=8,
                    controls=[
                        TaxButton(content="源泉税", on_click=self.button_pressed),
                        TaxButton(content="税額", on_click=self.button_pressed),
                        DiscountButton(content="割引", on_click=self.button_pressed),
                        MemoryButton(content="前回", on_click=self.button_pressed),
                        MemoryButton(content="前々回", on_click=self.button_pressed),
                    ]
                ),
                ft.Row(
                    spacing=8,
                    controls=[
                        ExtraActionButton(content="AC", on_click=self.button_pressed),
                        ExtraActionButton(content="±", on_click=self.button_pressed),
                        ExtraActionButton(content="%", on_click=self.button_pressed),
                        ActionButton(content="÷", on_click=self.button_pressed),
                    ]
                ),
                ft.Row(
                    spacing=8,
                    controls=[
                        DigitButton(content="7", on_click=self.button_pressed),
                        DigitButton(content="8", on_click=self.button_pressed),
                        DigitButton(content="9", on_click=self.button_pressed),
                        ActionButton(content="×", on_click=self.button_pressed),
                    ]
                ),
                ft.Row(
                    spacing=8,
                    controls=[
                        DigitButton(content="4", on_click=self.button_pressed),
                        DigitButton(content="5", on_click=self.button_pressed),
                        DigitButton(content="6", on_click=self.button_pressed),
                        ActionButton(content="−", on_click=self.button_pressed),
                    ]
                ),
                ft.Row(
                    spacing=8,
                    controls=[
                        DigitButton(content="1", on_click=self.button_pressed),
                        DigitButton(content="2", on_click=self.button_pressed),
                        DigitButton(content="3", on_click=self.button_pressed),
                        ActionButton(content="+", on_click=self.button_pressed),
                    ]
                ),
                ft.Row(
                    spacing=8,
                    controls=[
                        DigitButton(content="0", expand=2, on_click=self.button_pressed),
                        DigitButton(content=".", on_click=self.button_pressed),
                        ActionButton(content="=", on_click=self.button_pressed),
                    ]
                ),
            ]
        )

    # 計算の状態を最初の状態に戻す
    def reset(self):
        self.operand1 = 0
        self.operand2 = 0
        self.operator = "+"
        self.wait_operand = True

    # 数字を表示用に整える（例：2178.0 → "2178"）
    def format_number(self, num):
        if num % 1 == 0:
            return str(int(num))
        return str(num).rstrip("0").rstrip(".")

    # ためておいた数字と今の数字を、ためておいた記号で計算する
    def calculate(self, operand1, operand2, operator):
        if operator == "+":
            return operand1 + operand2
        if operator == "−":
            return operand1 - operand2
        if operator == "×":
            return operand1 * operand2
        if operator == "÷":
            if operand2 == 0:
                return 0
            return operand1 / operand2
        if operator == "割引":
            # 例：1000 割引 20 ＝ → 1000円の20%引きで800
            return operand1 * (1 - operand2 / 100)
        return operand2

    # どのボタンが押されても、まずここに来る
    def button_pressed(self, e):
        label = e.control.content
        display = self.result.value

        # --- 追加した5機能 ---
        if label == "源泉税":
            # 報酬の金額から、源泉徴収される税金（10.21%）だけを出す
            # 円未満は切り捨て
            self.result.value = str(math.floor(float(display) * 0.1021))
            self.wait_operand = True
            self.update()
            return
        if label == "税額":
            # 税込価格（10%）の中に含まれる消費税だけを取り出す
            value = float(display)
            self.result.value = str(math.floor(value - value / 1.1))
            self.wait_operand = True
            self.update()
            return
        if label == "前回":
            # メモリーから、1つ前の計算結果を呼び戻す
            if len(self.history) >= 1:
                self.result.value = self.format_number(self.history[0])
                self.wait_operand = True
            self.update()
            return
        if label == "前々回":
            # メモリーから、2つ前の計算結果を呼び戻す
            if len(self.history) >= 2:
                self.result.value = self.format_number(self.history[1])
                self.wait_operand = True
            self.update()
            return

        # --- ここから普通の電卓の動き ---
        if label == "AC":
            self.reset()
            self.result.value = "0"

        elif label in ("+", "−", "×", "÷", "=", "割引"):
            self.operand2 = float(display)
            result = self.calculate(self.operand1, self.operand2, self.operator)
            self.result.value = self.format_number(result)
            self.operand1 = result
            self.operator = label
            self.wait_operand = True
            if label == "=":
                # 計算結果をメモリーに覚える（新しい順に、最大2つまで）
                self.history.insert(0, result)
                self.history = self.history[:2]
                self.operand1 = 0
                self.operator = "+"

        elif label == "±":
            self.result.value = self.format_number(float(display) * -1)

        elif label == "%":
            self.result.value = self.format_number(float(display) / 100)

        elif label == ".":
            if self.wait_operand:
                self.result.value = "0."
                self.wait_operand = False
            elif "." not in display:
                self.result.value = display + "."

        else:  # 数字ボタン
            if self.wait_operand:
                self.result.value = label
                self.wait_operand = False
            elif display == "0":
                self.result.value = label
            else:
                self.result.value = display + label

        self.update()


def main(page: ft.Page):
    page.title = "Appleの電卓のパクリ"
    calc = CalcApp()
    page.add(calc)


if __name__ == "__main__":
    ft.run(main)