# -*- coding: utf-8 -*-
"""
进位制转换演示器
计算机导论课程项目 —— 十进制整数转换为二进制 / 十六进制，并展示逐步取余过程。

运行环境：Python 3.8+（仅使用内置库 tkinter，无需安装第三方包）
运行方式：python src/main.py
"""

import base64
import re
import tkinter as tk
from tkinter import ttk, messagebox

# 支持的最大绝对值，防止超大数导致循环过长、界面卡死
MAX_VALUE = 10 ** 18

# ---------- 深色主题配色 ----------
THEME_BG = "#1e1e2e"             # 主背景：深色
THEME_FG = "#cdd6f4"             # 主文字：浅色
THEME_MUTED = "#9399b2"          # 次要文字
THEME_SURFACE = "#181825"        # 输入框、结果区底色
THEME_BORDER = "#45475a"         # 默认边框、灰色按钮
THEME_BORDER_HOVER = "#585b70"   # 灰色按钮悬停
THEME_BORDER_PRESSED = "#313244" # 灰色按钮按下
THEME_BLUE = "#3b82f6"           # 转换按钮：蓝色
THEME_BLUE_HOVER = "#60a5fa"     # 转换按钮悬停
THEME_BLUE_PRESSED = "#2563eb"   # 转换按钮按下
THEME_FOCUS = "#89b4fa"          # 输入焦点边框

UI_FONT = ("Microsoft YaHei", 10)

# ---------- 短除取余树状图配色 ----------
TREE_BLUE = "#3b82f6"            # 被除数圆圈描边
TREE_BLUE_FILL = "#1d4ed8"       # 被除数圆圈填充
TREE_ORANGE = "#f59e0b"          # 余数圆圈描边
TREE_ORANGE_FILL = "#b45309"     # 余数圆圈填充
TREE_GREEN = "#4ade80"           # 最终结果的绿色大字
TREE_RESULT_BG = "#18332a"       # 绿色结果条底色
TREE_ARROW = "#9399b2"           # 带箭头连线

# 内嵌的 64×64 程序图标（PNG），避免依赖外部图片或系统图标路径
APP_ICON_BASE64 = (
    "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"
)


def parse_division_steps(steps):
    """
    从 convert_number(..., show_steps=True) 生成的文字过程行中解析树状图所需数据。

    :param steps: 过程行列表，例如 ["13 ÷ 2 = 6 余 1", ..., "余数逆序排列 → 1101"]
    :return: (divisions, result)；divisions 为每步的被除数/除数/商/余数字典列表，
             result 为最终转换结果字符串（含负数的负号）
    """
    step_re = re.compile(r"^(\d+)\s*÷\s*(\d+)\s*=\s*(\d+)\s*余\s*(\d+)$")
    result_re = re.compile(r"余数逆序排列\s*→\s*(.+)$")
    negative_re = re.compile(r"原数为负数，结果前补负号\s*→\s*(.+)$")

    divisions = []
    result = ""
    for line in steps:
        text = str(line).strip()
        match = step_re.match(text)
        if match:
            divisions.append({
                "dividend": int(match.group(1)),
                "divisor": int(match.group(2)),
                "quotient": int(match.group(3)),
                "remainder": int(match.group(4)),
            })
            continue
        match = result_re.search(text)
        if match:
            result = match.group(1).strip()
        match = negative_re.search(text)
        if match:
            result = match.group(1).strip()
    return divisions, result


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
        root.geometry("700x960")
        root.resizable(False, False)

        self._build_style()
        self._build_window_icon()
        self._build_widgets()

    def _build_style(self):
        """设置深色主题、按钮配色与悬停反馈，以及输入区、结果区的样式。"""
        # 顶层 tk.Tk 本身不受 ttk 样式控制，需要单独铺上深色底。
        self.root.configure(bg=THEME_BG)

        style = ttk.Style(self.root)
        try:
            # clam 主题允许自定义按钮背景、边框和不同状态下的颜色。
            if "clam" in style.theme_names():
                style.theme_use("clam")
            style.configure(".", font=UI_FONT)
        except tk.TclError:
            style.configure(".", font=("Arial", 10))

        # ---- 全局底色与文字 ----
        style.configure(
            ".",
            background=THEME_BG,
            foreground=THEME_FG,
            fieldbackground=THEME_SURFACE,
            bordercolor=THEME_BORDER,
            lightcolor=THEME_BG,
            darkcolor=THEME_BG,
            troughcolor=THEME_BG,
        )
        style.configure("TFrame", background=THEME_BG)
        style.configure(
            "Title.TLabel",
            background=THEME_BG,
            foreground=THEME_FG,
            font=("Microsoft YaHei", 17, "bold"),
        )
        style.configure(
            "Subtitle.TLabel",
            background=THEME_BG,
            foreground=THEME_MUTED,
            font=("Microsoft YaHei", 9),
        )
        style.configure(
            "Field.TLabel",
            background=THEME_BG,
            foreground=THEME_FG,
            font=("Microsoft YaHei", 10),
        )

        # ---- 按钮：默认/悬停/按下三种状态 ----
        button_base = {
            "font": ("Microsoft YaHei", 10, "bold"),
            "padding": (22, 8),
            "relief": "flat",
            "borderwidth": 1,
            "focuscolor": THEME_FOCUS,
        }
        style.configure(
            "Primary.TButton",
            background=THEME_BLUE,
            foreground="#ffffff",
            bordercolor=THEME_BLUE,
            lightcolor=THEME_BLUE,
            darkcolor=THEME_BLUE,
            **button_base,
        )
        style.map(
            "Primary.TButton",
            background=[
                ("pressed", THEME_BLUE_PRESSED),
                ("active", THEME_BLUE_HOVER),
            ],
            foreground=[("pressed", "#ffffff"), ("active", "#ffffff")],
            bordercolor=[
                ("pressed", THEME_BLUE_PRESSED),
                ("active", THEME_BLUE_HOVER),
            ],
            lightcolor=[
                ("pressed", THEME_BLUE_PRESSED),
                ("active", THEME_BLUE_HOVER),
            ],
            darkcolor=[
                ("pressed", THEME_BLUE_PRESSED),
                ("active", THEME_BLUE_HOVER),
            ],
        )
        style.configure(
            "Secondary.TButton",
            background=THEME_BORDER,
            foreground=THEME_FG,
            bordercolor=THEME_BORDER,
            lightcolor=THEME_BORDER,
            darkcolor=THEME_BORDER,
            **button_base,
        )
        style.map(
            "Secondary.TButton",
            background=[
                ("pressed", THEME_BORDER_PRESSED),
                ("active", THEME_BORDER_HOVER),
            ],
            foreground=[("pressed", THEME_FG), ("active", "#ffffff")],
            bordercolor=[
                ("pressed", THEME_BORDER_PRESSED),
                ("active", THEME_BORDER_HOVER),
            ],
            lightcolor=[
                ("pressed", THEME_BORDER_PRESSED),
                ("active", THEME_BORDER_HOVER),
            ],
            darkcolor=[
                ("pressed", THEME_BORDER_PRESSED),
                ("active", THEME_BORDER_HOVER),
            ],
        )

        # ---- 输入框：深底浅字、内边距、焦点边框 ----
        style.configure(
            "Dark.TEntry",
            fieldbackground=THEME_SURFACE,
            foreground=THEME_FG,
            insertcolor=THEME_FG,
            bordercolor=THEME_BORDER,
            lightcolor=THEME_BORDER,
            darkcolor=THEME_BORDER,
            padding=(12, 8),
            relief="flat",
            insertwidth=2,
            selectbackground=THEME_BLUE,
            selectforeground="#ffffff",
        )
        style.map(
            "Dark.TEntry",
            bordercolor=[("focus", THEME_FOCUS)],
            lightcolor=[("focus", THEME_FOCUS)],
            darkcolor=[("focus", THEME_FOCUS)],
            fieldbackground=[("disabled", THEME_BG)],
            foreground=[("disabled", THEME_MUTED)],
        )

        # ---- 复选框与滚动条 ----
        style.configure(
            "Dark.TCheckbutton",
            background=THEME_BG,
            foreground=THEME_FG,
            focuscolor=THEME_BG,
            font=UI_FONT,
            padding=(2, 2),
            indicatorbackground=THEME_SURFACE,
            indicatorforeground=THEME_FG,
            upperbordercolor=THEME_BORDER,
            lowerbordercolor=THEME_BORDER,
        )
        style.map(
            "Dark.TCheckbutton",
            background=[("active", THEME_BG)],
            foreground=[("active", THEME_FG), ("selected", THEME_FG)],
            indicatorbackground=[("selected", THEME_BLUE), ("active", THEME_BORDER_HOVER)],
            indicatorforeground=[("selected", "#ffffff")],
            upperbordercolor=[("selected", THEME_BLUE), ("active", THEME_BLUE_HOVER)],
            lowerbordercolor=[("selected", THEME_BLUE), ("active", THEME_BLUE_HOVER)],
        )
        style.configure(
            "Dark.Vertical.TScrollbar",
            background=THEME_BORDER,
            troughcolor=THEME_BG,
            bordercolor=THEME_BG,
            arrowcolor=THEME_FG,
            lightcolor=THEME_BORDER,
            darkcolor=THEME_BORDER,
            gripcount=0,
            arrowsize=14,
        )
        style.map(
            "Dark.Vertical.TScrollbar",
            background=[("pressed", THEME_BLUE), ("active", THEME_BORDER_HOVER)],
        )

    def _build_window_icon(self):
        """给窗口设置一个自绘的渐变色“10”图标。"""
        try:
            self._icon = tk.PhotoImage(data=base64.b64decode(APP_ICON_BASE64), format="png")
            self.root.iconphoto(True, self._icon)
        except tk.TclError:
            # 个别精简版 Tk 不支持 PNG 图标时不影响程序主要功能。
            self._icon = None

    def _build_widgets(self):
        # ---------- 标题区 ----------
        header = ttk.Frame(self.root, padding=(24, 18, 24, 2))
        header.pack(fill="x")
        ttk.Label(header, text="进位制转换演示器", style="Title.TLabel").pack(anchor="w")
        ttk.Label(
            header,
            text="十进制  →  二进制 / 十六进制  ·  逐步取余演示",
            style="Subtitle.TLabel",
        ).pack(anchor="w", pady=(2, 0))

        # ---------- 顶部：输入区 ----------
        top = ttk.Frame(self.root, padding=(24, 12, 24, 6))
        top.pack(fill="x")

        ttk.Label(top, text="输入十进制整数", style="Field.TLabel").pack(side="left")
        self.entry = ttk.Entry(top, width=22, style="Dark.TEntry")
        self.entry.pack(side="left", padx=(12, 0))
        self.entry.bind("<Return>", lambda event: self.on_convert())
        self.entry.focus_set()

        # ---------- 中部：按钮区 ----------
        mid = ttk.Frame(self.root, padding=(24, 4, 24, 10))
        mid.pack(fill="x")

        ttk.Button(mid, text="转换", command=self.on_convert, style="Primary.TButton").pack(side="left")
        ttk.Button(mid, text="清空", command=self.on_clear, style="Secondary.TButton").pack(
            side="left", padx=(10, 0)
        )

        self.show_steps = tk.BooleanVar(value=True)
        ttk.Checkbutton(
            mid, text="显示计算过程", variable=self.show_steps, style="Dark.TCheckbutton"
        ).pack(
            side="left", padx=(18, 0)
        )

        # ---------- 底部：树状图区 + 结果区 ----------
        bottom = ttk.Frame(self.root, padding=(24, 0, 24, 22))
        bottom.pack(fill="both", expand=True)

        # 短除取余树状图：蓝色圆圈为被除数，橙色圆圈为余数，带箭头连线
        self.tree_area = ttk.Frame(bottom)
        self.tree_canvas = tk.Canvas(
            self.tree_area,
            width=620,
            height=410,
            bg=THEME_SURFACE,
            highlightthickness=1,
            highlightbackground=THEME_BORDER,
            highlightcolor=THEME_FOCUS,
            bd=0,
        )
        self.tree_canvas.pack(side="left", fill="x")
        tree_scrollbar = ttk.Scrollbar(
            self.tree_area,
            orient="vertical",
            command=self.tree_canvas.yview,
            style="Dark.Vertical.TScrollbar",
        )
        tree_scrollbar.pack(side="right", fill="y")
        self.tree_canvas.configure(yscrollcommand=tree_scrollbar.set)
        self.tree_area.pack(side="top", fill="x", pady=(0, 10))

        # tk.Text 不是 ttk 控件，需要直接设置配色、边框和内边距。
        self.text = tk.Text(
            bottom,
            wrap="word",
            height=15,
            bg=THEME_SURFACE,
            fg=THEME_FG,
            insertbackground=THEME_FG,
            selectbackground=THEME_BLUE,
            selectforeground="#ffffff",
            relief="flat",
            borderwidth=0,
            highlightthickness=1,
            highlightbackground=THEME_BORDER,
            highlightcolor=THEME_FOCUS,
            padx=14,
            pady=12,
            font=UI_FONT,
            spacing1=2,
            spacing3=2,
        )
        self.text.pack(side="left", fill="both", expand=True)

        scrollbar = ttk.Scrollbar(
            bottom,
            orient="vertical",
            command=self.text.yview,
            style="Dark.Vertical.TScrollbar",
        )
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

        # 勾选「显示计算过程」时，把纯文字步骤绘制成短除取余树状图
        if self.show_steps.get():
            self.tree_area.pack(side="top", fill="x", pady=(0, 10), before=self.text)
            self.draw_division_tree(bin_steps)
        else:
            self.tree_area.pack_forget()
            self.tree_canvas.delete("all")

    def on_clear(self):
        self.entry.delete(0, "end")
        self._set_text("")
        self.tree_canvas.delete("all")
        self.tree_area.pack_forget()
        self.entry.focus_set()

    # ---------- 可视化 ----------
    def draw_division_tree(self, steps):
        """
        在 Canvas 上绘制「短除取余」树状图。

        每个被除数用蓝色圆圈表示，每个余数用橙色圆圈表示，
        圆圈之间用带箭头的线连接（向右取余、向下继续整除）；
        底部用绿色大字显示「余数倒序排列」后的最终结果。

        :param steps: convert_number(..., show_steps=True) 返回的过程行列表
        """
        canvas = self.tree_canvas
        canvas.delete("all")
        divisions, result = parse_division_steps(steps)
        if not divisions:
            return

        base = divisions[0]["divisor"]
        digits = "0123456789ABCDEF"
        base_name = "二进制" if base == 2 else "%d 进制" % base
        if not result:
            result = "".join(digits[step["remainder"]] for step in reversed(divisions))
        canvas_width = 620

        # 布局参数
        x_dividend = 135       # 被除数（蓝色圆圈）中心 x
        x_remainder = 355      # 余数（橙色圆圈）中心 x
        x_reverse = 470        # 倒序读取的竖直虚线 x
        r_blue = 19
        r_orange = 18
        y0 = 84                # 第一行中心 y
        row_gap = 58

        # 标题与图例
        canvas.create_text(
            20, 18, anchor="nw",
            text="短除取余树状图（%s ÷ %d）" % (base_name, base),
            fill=THEME_FG, font=("Microsoft YaHei", 12, "bold"),
        )
        canvas.create_oval(424, 16, 438, 30, fill=TREE_BLUE_FILL, outline=TREE_BLUE, width=2)
        canvas.create_text(444, 23, anchor="w", text="被除数", fill=THEME_MUTED,
                           font=("Microsoft YaHei", 9))
        canvas.create_oval(514, 16, 528, 30, fill=TREE_ORANGE_FILL, outline=TREE_ORANGE, width=2)
        canvas.create_text(534, 23, anchor="w", text="余数", fill=THEME_MUTED,
                           font=("Microsoft YaHei", 9))
        canvas.create_line(20, 38, canvas_width - 20, 38, fill=THEME_BORDER, width=1)
        canvas.create_text(x_dividend, 54, anchor="center", text="被除数",
                           fill=THEME_MUTED, font=("Microsoft YaHei", 9))
        canvas.create_text(x_remainder, 54, anchor="center", text="余数",
                           fill=THEME_MUTED, font=("Microsoft YaHei", 9))

        n = len(divisions)
        blue_rows = [(step["dividend"], y0 + i * row_gap) for i, step in enumerate(divisions)]
        orange_rows = [(step["remainder"], y0 + i * row_gap) for i, step in enumerate(divisions)]
        # 最后一步的商作为终止节点（通常为 0），若与最后一个被除数相同则不重复绘制
        last_q = divisions[-1]["quotient"]
        if last_q != divisions[-1]["dividend"]:
            blue_rows.append((last_q, y0 + n * row_gap))

        arrow_style = {"arrow": tk.LAST, "arrowshape": (10, 12, 5),
                       "fill": TREE_ARROW, "width": 2}

        # 先画带箭头的连线，避免箭头压在圆圈上
        for i, step in enumerate(divisions):
            y = y0 + i * row_gap
            # 被除数 → 余数（水平箭头）
            canvas.create_line(
                x_dividend + r_blue + 4, y, x_remainder - r_orange - 6, y,
                **arrow_style,
            )
            canvas.create_text((x_dividend + x_remainder) // 2, y - 10,
                               text="余", fill=THEME_MUTED,
                               font=("Microsoft YaHei", 9))
            # 被除数 → 下一行被除数（竖直箭头，商继续参与下一轮短除）
            if i + 1 < len(blue_rows):
                y_next = blue_rows[i + 1][1]
                canvas.create_line(
                    x_dividend, y + r_blue + 4, x_dividend, y_next - r_blue - 6,
                    **arrow_style,
                )
                canvas.create_text(
                    x_dividend + 14, (y + y_next) // 2, anchor="w",
                    text="÷%d = %d" % (base, step["quotient"]),
                    fill=THEME_MUTED, font=("Microsoft YaHei", 8),
                )

        # 右侧虚线与向上箭头，提示「余数从下往上倒序读取」
        y_top = y0
        y_bottom = y0 + (n - 1) * row_gap
        for i in range(n):
            y = y0 + i * row_gap
            canvas.create_line(
                x_remainder + r_orange + 6, y, x_reverse, y,
                fill=TREE_GREEN, dash=(3, 4), width=1,
            )
        if n > 1:
            canvas.create_line(
                x_reverse, y_bottom, x_reverse, y_top,
                arrow=tk.LAST, arrowshape=(10, 12, 5),
                fill=TREE_GREEN, width=2,
            )
            for idx, ch in enumerate("倒序读取"):
                canvas.create_text(
                    x_reverse + 14, (y_top + y_bottom) // 2 - 24 + idx * 16,
                    anchor="center", text=ch, fill=TREE_GREEN,
                    font=("Microsoft YaHei", 10, "bold"),
                )

        # 画被除数（蓝色圆圈）与余数（橙色圆圈）
        for value, y in blue_rows:
            canvas.create_oval(
                x_dividend - r_blue, y - r_blue, x_dividend + r_blue, y + r_blue,
                fill=TREE_BLUE_FILL, outline=TREE_BLUE, width=2,
            )
            canvas.create_text(x_dividend, y, text=str(value), fill="#ffffff",
                               font=("Microsoft YaHei", 12, "bold"))
        if len(blue_rows) > n:
            canvas.create_text(
                x_dividend - r_blue - 8, blue_rows[-1][1], anchor="e",
                text="商为 0，停止", fill=THEME_MUTED,
                font=("Microsoft YaHei", 8),
            )
        for rem, y in orange_rows:
            canvas.create_oval(
                x_remainder - r_orange, y - r_orange,
                x_remainder + r_orange, y + r_orange,
                fill=TREE_ORANGE_FILL, outline=TREE_ORANGE, width=2,
            )
            canvas.create_text(x_remainder, y, text=digits[rem], fill="#ffffff",
                               font=("Microsoft YaHei", 12, "bold"))
            if rem >= 10:
                canvas.create_text(
                    x_remainder, y + r_orange + 11, anchor="n",
                    text="(%d)" % rem, fill=THEME_MUTED,
                    font=("Microsoft YaHei", 8),
                )

        # 底部绿色大字显示最终结果
        y_result = blue_rows[-1][1] + 48
        canvas.create_rectangle(
            30, y_result - 24, canvas_width - 30, y_result + 24,
            fill=TREE_RESULT_BG, outline=TREE_GREEN, width=1,
        )
        canvas.create_text(
            canvas_width // 2, y_result, anchor="center",
            text="余数倒序排列 → %s" % result,
            fill=TREE_GREEN, font=("Microsoft YaHei", 18, "bold"),
        )

        total_height = y_result + 40
        canvas.configure(height=min(total_height, 410),
                         scrollregion=(0, 0, canvas_width, total_height))
        canvas.yview_moveto(0.0)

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
