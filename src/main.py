# -*- coding: utf-8 -*-
"""
进位制转换演示器
计算机导论课程项目 —— 十进制整数转换为二进制 / 十六进制，并展示逐步取余过程。

运行环境：Python 3.8+（仅使用内置库 tkinter，无需安装第三方包）
运行方式：python src/main.py
"""

import tkinter as tk
from tkinter import ttk, messagebox

# 支持的最大绝对值，防止超大数导致循环过长、界面卡死
MAX_VALUE = 10 ** 18


def convert_number(num, base, show_steps=False):
    """
    把十进制整数 num 转换为 base 进制字符串。

    :param num:        十进制整数
    :param base:       目标进制（2 或 16）
    :param show_steps: 是否返回逐步取余过程
    :return: (结果字符串, 过程行列表)；show_steps=False 时过程为空列表
    """
    if num == 0:
        return "0", (["0 ÷ %d = 0 余 0" % base] if show_steps else [])

    if abs(num) > MAX_VALUE:
        raise ValueError("数值超出支持范围（绝对值需 ≤ 10^18）")

    digits = "0123456789ABCDEF"
    negative = num < 0
    n = abs(num)
    remainders = []      # 每步的余数
    steps = []           # 每步的文字描述

    # 逐次取余，余数就是目标进制从低位到高位的每一位
    while n > 0:
        quotient, remainder = divmod(n, base)
        steps.append("%d ÷ %d = %d 余 %d" % (n, base, quotient, remainder))
        remainders.append(digits[remainder])
        n = quotient

    if show_steps:
        steps.append("余数逆序排列 → " + "".join(reversed(remainders)))

    result = "".join(reversed(remainders))
    if negative:
        result = "-" + result
        if show_steps:
            steps.append("原数为负数，结果前补负号 → " + result)

    return result, steps


class ConverterApp:
    """主窗口：输入十进制数，输出二进制与十六进制，并可展示计算过程。"""

    def __init__(self, root):
        self.root = root
        root.title("进位制转换演示器")
        root.geometry("560x480")
        root.resizable(False, False)

        self._build_style()
        self._build_widgets()

    def _build_style(self):
        """统一字体，避免不同系统回退成难看的默认字体。"""
        style = ttk.Style()
        try:
            style.configure(".", font=("Microsoft YaHei", 10))
            style.configure("TButton", font=("Microsoft YaHei", 10))
        except tk.TclError:
            style.configure(".", font=("Arial", 10))

    def _build_widgets(self):
        # ---------- 顶部：输入区 ----------
        top = ttk.Frame(self.root, padding=(16, 16, 16, 8))
        top.pack(fill="x")

        ttk.Label(top, text="输入十进制整数：").pack(side="left")
        self.entry = ttk.Entry(top, width=24)
        self.entry.pack(side="left", padx=(8, 0))
        self.entry.bind("<Return>", lambda event: self.on_convert())
        self.entry.focus_set()

        # ---------- 中部：按钮区 ----------
        mid = ttk.Frame(self.root, padding=(16, 4, 16, 8))
        mid.pack(fill="x")

        ttk.Button(mid, text="转换", command=self.on_convert).pack(side="left")
        ttk.Button(mid, text="清空", command=self.on_clear).pack(side="left", padx=(10, 0))

        self.show_steps = tk.BooleanVar(value=True)
        ttk.Checkbutton(mid, text="显示计算过程", variable=self.show_steps).pack(
            side="left", padx=(16, 0)
        )

        # ---------- 底部：结果区 ----------
        bottom = ttk.Frame(self.root, padding=(16, 0, 16, 16))
        bottom.pack(fill="both", expand=True)

        self.text = tk.Text(bottom, wrap="word", height=16)
        self.text.pack(side="left", fill="both", expand=True)

        scrollbar = ttk.Scrollbar(bottom, orient="vertical", command=self.text.yview)
        scrollbar.pack(side="right", fill="y")
        self.text.configure(yscrollcommand=scrollbar.set, state="disabled")

    # ---------- 事件处理 ----------
    def on_convert(self):
        raw = self.entry.get().strip()
        if raw == "":
            messagebox.showwarning("提示", "请先输入一个十进制整数")
            return

        try:
            num = int(raw)
        except ValueError:
            messagebox.showerror("输入错误", "请输入合法的十进制整数，例如 13 或 -25")
            self.entry.delete(0, "end")
            self.entry.focus_set()
            return

        try:
            binary, bin_steps = convert_number(num, 2, self.show_steps.get())
            hex_str, hex_steps = convert_number(num, 16, self.show_steps.get())
        except ValueError as err:
            messagebox.showerror("超出范围", str(err))
            return

        lines = []
        lines.append("【转换过程】")
        if self.show_steps.get():
            lines.extend(self._format_steps(bin_steps))
        else:
            lines.append("（未勾选「显示计算过程」，此处省略）")
        lines.append("")
        lines.append("=" * 46)
        lines.append("【结果】")
        lines.append("十进制：%d" % num)
        lines.append("二进制：%s" % binary)
        lines.append("十六进制：%s" % hex_str)

        self._set_text("\n".join(lines))

    def on_clear(self):
        self.entry.delete(0, "end")
        self._set_text("")
        self.entry.focus_set()

    # ---------- 工具方法 ----------
    @staticmethod
    def _format_steps(steps):
        """过程行数过多时截断，避免界面被刷满。"""
        limit = 50
        if len(steps) <= limit:
            return steps
        head = steps[:20]
        tail = steps[-20:]
        return head + ["…… 中间省略 %d 行 ……" % (len(steps) - 40)] + tail

    def _set_text(self, content):
        self.text.config(state="normal")
        self.text.delete("1.0", "end")
        self.text.insert("1.0", content)
        self.text.config(state="disabled")


def main():
    root = tk.Tk()
    ConverterApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()