# -*- coding: utf-8 -*-
"""
主程序（UI 界面 + 动画控制 + 事件响应）。
基于 Tkinter 实现，不依赖第三方库，开箱即运行。
运行方式：python main.py
"""
import random
import tkinter as tk
from tkinter import ttk

from sorters import ALGORITHMS, ALGO_INFO

# 各状态对应的柱子颜色（与网页版保持一致的清晰语义色）
COLOR_BG = "#0A1222"         # 画布深蓝背景
COLOR_DEFAULT = "#4FC3F7"    # 普通未排序柱：浅蓝
COLOR_DIM = "#21415C"        # 非当前工作区间：暗蓝灰
COLOR_COMPARE = "#FFCA64"    # 正在比较：琥珀金
COLOR_SCAN = "#67E8F9"       # 非比较扫描：亮青色
COLOR_SWAP = "#FB7185"       # 正在交换 / 写入：珊瑚粉红
COLOR_SORTED = "#4ADE80"     # 已就位：翠绿色
COLOR_PIVOT = "#C084FC"      # 基准 / 极值 / key：紫罗兰
COLOR_RANGE = "#93C5FD"      # 区间指示条

DATA_MODES = ("随机分布", "近乎有序", "完全逆序", "大量重复", "山峰分布")


class SortVisualizer:
    def __init__(self, root):
        self.root = root
        self.root.title("SORT-VISUALIZER // 经典排序算法可视化演示器")
        self.root.geometry("1160x720")
        self.root.minsize(960, 620)

        # 运行状态
        self.data = []
        self.original_data = []
        self.gen = None
        self.playing = False
        self.finished = False
        self.compare_count = 0
        self.swap_count = 0
        self.write_count = 0
        self.step_count = 0
        self.sorted_set = set()
        self.pivot_set = set()
        self.highlight = {}
        self.active_range = None
        self.phase_text = "就绪"
        self.current_step = ""
        self.history = []
        self._after_id = None

        self._build_controls()
        self._build_legend()
        self._build_canvas()
        self._build_info_bar()
        self._bind_shortcuts()
        self.generate_data()

    # ---------------- 控件区 ----------------
    def _build_controls(self):
        bar = ttk.Frame(self.root, padding=(10, 8))
        bar.pack(side=tk.TOP, fill=tk.X)

        ttk.Label(bar, text="算法：").pack(side=tk.LEFT)
        self.algo_var = tk.StringVar(value="冒泡排序")
        self.algo_box = ttk.Combobox(
            bar, textvariable=self.algo_var, state="readonly",
            values=list(ALGORITHMS.keys()), width=11,
        )
        self.algo_box.pack(side=tk.LEFT, padx=(0, 8))
        self.algo_box.bind("<<ComboboxSelected>>", lambda e: self.reset())

        ttk.Label(bar, text="数据：").pack(side=tk.LEFT)
        self.mode_var = tk.StringVar(value="随机分布")
        self.mode_box = ttk.Combobox(
            bar, textvariable=self.mode_var, state="readonly",
            values=DATA_MODES, width=9,
        )
        self.mode_box.pack(side=tk.LEFT, padx=(0, 8))
        self.mode_box.bind("<<ComboboxSelected>>", lambda e: self.generate_data())

        ttk.Button(bar, text="生成", command=self.generate_data, width=5).pack(side=tk.LEFT, padx=2)
        self.start_btn = ttk.Button(bar, text="开始", command=self.start, width=5)
        self.start_btn.pack(side=tk.LEFT, padx=2)
        ttk.Button(bar, text="暂停", command=self.pause, width=5).pack(side=tk.LEFT, padx=2)
        ttk.Button(bar, text="单步", command=self.step_once, width=5).pack(side=tk.LEFT, padx=2)
        ttk.Button(bar, text="上一步", command=self.step_back, width=6).pack(side=tk.LEFT, padx=2)
        ttk.Button(bar, text="重置", command=self.reset, width=5).pack(side=tk.LEFT, padx=2)

        # 速度滑块：数值越大越快（延迟越小）
        ttk.Label(bar, text="速度").pack(side=tk.LEFT, padx=(12, 2))
        self.speed = tk.IntVar(value=5)
        self.speed_lbl = ttk.Label(bar, text="5", width=2)
        ttk.Scale(
            bar, from_=1, to=10, variable=self.speed,
            orient=tk.HORIZONTAL, length=90,
            command=lambda v: self.speed_lbl.config(text=str(int(float(v)))),
        ).pack(side=tk.LEFT)
        self.speed_lbl.pack(side=tk.LEFT, padx=(2, 6))

        # 数据数量滑块
        ttk.Label(bar, text="数量").pack(side=tk.LEFT, padx=(6, 2))
        self.size = tk.IntVar(value=28)
        self.size_lbl = ttk.Label(bar, text="28", width=2)
        ttk.Scale(
            bar, from_=8, to=80, variable=self.size,
            orient=tk.HORIZONTAL, length=90,
            command=self._on_size_change,
        ).pack(side=tk.LEFT)
        self.size_lbl.pack(side=tk.LEFT, padx=(2, 0))

    def _on_size_change(self, val):
        n = int(float(val))
        self.size_lbl.config(text=str(n))
        self.generate_data()

    def _build_legend(self):
        leg = ttk.Frame(self.root, padding=(10, 2))
        leg.pack(side=tk.TOP, fill=tk.X)
        items = (
            ("未排序", COLOR_DEFAULT),
            ("比较", COLOR_COMPARE),
            ("扫描", COLOR_SCAN),
            ("交换/写入", COLOR_SWAP),
            ("基准/极值", COLOR_PIVOT),
            ("已就位", COLOR_SORTED),
        )
        for label, color in items:
            swatch = tk.Label(leg, bg=color, width=2, height=1)
            swatch.pack(side=tk.LEFT, padx=(0, 3))
            ttk.Label(leg, text=label).pack(side=tk.LEFT, padx=(0, 12))

        self.phase_lbl = ttk.Label(leg, text="阶段：就绪", foreground="#0369A1")
        self.phase_lbl.pack(side=tk.RIGHT)

    def _build_canvas(self):
        self.canvas = tk.Canvas(self.root, bg=COLOR_BG, highlightthickness=0)
        self.canvas.pack(side=tk.TOP, fill=tk.BOTH, expand=True)

    def _build_info_bar(self):
        bottom = ttk.Frame(self.root, padding=(10, 6))
        bottom.pack(side=tk.BOTTOM, fill=tk.X)
        self.algo_desc_lbl = ttk.Label(bottom, text="", anchor="w")
        self.algo_desc_lbl.pack(side=tk.TOP, fill=tk.X)
        self.info_lbl = ttk.Label(bottom, text="", anchor="w")
        self.info_lbl.pack(side=tk.TOP, fill=tk.X, pady=(2, 0))

    def _bind_shortcuts(self):
        self.root.bind("<space>", lambda e: self.pause() if self.playing else self.start())
        self.root.bind("<Right>", lambda e: self.step_once())
        self.root.bind("<Left>", lambda e: self.step_back())
        self.root.bind("r", lambda e: self.reset())
        self.root.bind("R", lambda e: self.reset())

    # ---------------- 数据生成与重置 ----------------
    def generate_data(self):
        """按所选分布生成新数据并重置状态。"""
        n = int(self.size.get())
        mode = self.mode_var.get()
        if mode == "随机分布":
            arr = [random.randint(10, 100) for _ in range(n)]
        elif mode == "近乎有序":
            arr = [10 + round(i * 80 / max(1, n - 1)) + random.randint(0, 4) for i in range(n)]
            for _ in range(max(2, n // 10)):
                i = random.randint(0, max(0, n - 2))
                arr[i], arr[i + 1] = arr[i + 1], arr[i]
        elif mode == "完全逆序":
            arr = [100 - round(i * 88 / max(1, n - 1)) for i in range(n)]
        elif mode == "大量重复":
            vals = [18, 38, 58, 78, 96]
            arr = [random.choice(vals) for _ in range(n)]
        else:  # 山峰分布
            mid = n // 2
            arr = [
                max(10, round(15 + (1 - abs(i - mid) / max(1, mid)) * 80 + random.randint(-3, 3)))
                for i in range(n)
            ]

        self.data = arr
        self.original_data = list(arr)
        self.reset()

    def reset(self):
        """恢复到初始未排序状态，准备重新排序。"""
        self.pause()
        self.data = list(self.original_data)
        self.gen = None
        self.finished = False
        self.compare_count = 0
        self.swap_count = 0
        self.write_count = 0
        self.step_count = 0
        self.sorted_set = set()
        self.pivot_set = set()
        self.highlight = {}
        self.active_range = None
        self.phase_text = "就绪"
        self.current_step = "就绪：选择算法后点击“开始”或“单步”（空格开始/暂停，←/→单步回退）。"
        self.history = []
        self.start_btn.config(text="开始")
        self.draw_bars()
        self.update_info()

    # ---------------- 绘制 ----------------
    def draw_bars(self):
        """根据 self.data 重绘柱状图、数值标签与活动区间指示条。"""
        self.canvas.delete("all")
        cw = self.canvas.winfo_width()
        ch = self.canvas.winfo_height()
        if cw < 50:
            cw = 980
        if ch < 50:
            ch = 500
        n = len(self.data)
        if n == 0:
            return
        pad_x = 14
        usable_w = max(100, cw - pad_x * 2)
        bar_w = usable_w / n
        max_val = max(1, max(self.data))
        y_bottom = ch - 26
        max_h = max(60, y_bottom - 24)

        for i, value in enumerate(self.data):
            x0 = pad_x + i * bar_w
            x1 = x0 + max(1.5, bar_w - 2)
            h = (value / max_val) * max_h
            y0 = y_bottom - h

            if i in self.sorted_set:
                color = COLOR_SORTED
            elif i in self.highlight:
                color = self.highlight[i]
            elif i in self.pivot_set:
                color = COLOR_PIVOT
            elif self.active_range and (i < self.active_range[0] or i > self.active_range[1]):
                color = COLOR_DIM
            else:
                color = COLOR_DEFAULT

            self.canvas.create_rectangle(x0, y0, x1, y_bottom, fill=color, outline="")
            if n <= 32:
                self.canvas.create_text(
                    (x0 + x1) / 2, y0 - 8, text=str(value),
                    fill="#D8EEFF", font=("Consolas", 8),
                )

        # 绘制当前工作区间指示条
        if self.active_range and not self.finished:
            lo, hi = self.active_range
            rx0 = pad_x + lo * bar_w
            rx1 = pad_x + (hi + 1) * bar_w - 2
            self.canvas.create_rectangle(rx0, y_bottom + 6, rx1, y_bottom + 11, fill=COLOR_RANGE, outline="")

    # ---------------- 动画控制 ----------------
    def _ensure_generator(self):
        if self.gen is None:
            algo_name = self.algo_var.get()
            self.gen = ALGORITHMS[algo_name](self.data)
            self.phase_text = f"执行 {algo_name}"
            self.current_step = "开始执行：" + algo_name

    def _snapshot(self):
        return {
            "data": list(self.data),
            "sorted": set(self.sorted_set),
            "pivot": set(self.pivot_set),
            "highlight": dict(self.highlight),
            "range": tuple(self.active_range) if self.active_range else None,
            "phase": self.phase_text,
            "step": self.current_step,
            "cmp": self.compare_count,
            "sw": self.swap_count,
            "wr": self.write_count,
            "cnt": self.step_count,
            "finished": self.finished,
        }

    def _restore(self, snap):
        self.data = list(snap["data"])
        self.sorted_set = set(snap["sorted"])
        self.pivot_set = set(snap["pivot"])
        self.highlight = dict(snap["highlight"])
        self.active_range = snap["range"]
        self.phase_text = snap["phase"]
        self.current_step = snap["step"]
        self.compare_count = snap["cmp"]
        self.swap_count = snap["sw"]
        self.write_count = snap["wr"]
        self.step_count = snap["cnt"]
        self.finished = snap["finished"]

    def start(self):
        """开始或继续自动播放；若已完成则重置后重放。"""
        if self.finished:
            self.reset()
        self._ensure_generator()
        if not self.playing:
            self.playing = True
            self.start_btn.config(text="运行中")
            self._tick()

    def pause(self):
        """暂停自动播放。"""
        self.playing = False
        if self._after_id is not None:
            self.root.after_cancel(self._after_id)
            self._after_id = None
        if not self.finished:
            self.start_btn.config(text="开始")

    def step_once(self):
        """单步执行一个动作。"""
        self.pause()
        if self.finished:
            return
        self._ensure_generator()
        self._run_one_step()

    def step_back(self):
        """回退到上一步（重建生成器并快进到 step_count - 1，保证生成器状态同步）。"""
        self.pause()
        if not self.history:
            return
        snap = self.history.pop()
        target_steps = snap["cnt"]
        self._restore(snap)
        # 同步重建生成器位置，以便后续继续播放/单步
        algo_name = self.algo_var.get()
        replay_data = list(self.original_data)
        self.gen = ALGORITHMS[algo_name](replay_data)
        for _ in range(target_steps):
            try:
                next(self.gen)
            except StopIteration:
                break
        self.data = replay_data
        self.start_btn.config(text="开始")
        self.draw_bars()
        self.update_info()

    def _tick(self):
        if not self.playing:
            return
        sp = self.speed.get()
        delays = (340, 240, 170, 115, 78, 50, 32, 18, 10, 5)
        delay = delays[max(0, min(9, sp - 1))]
        batch = 3 if sp == 10 else (2 if sp == 9 else 1)

        done = False
        for _ in range(batch):
            done = self._run_one_step(redraw=False)
            if done:
                break
        if not done:
            self.draw_bars()
            self.update_info()
            if self.playing:
                self._after_id = self.root.after(delay, self._tick)

    def _run_one_step(self, redraw=True):
        try:
            action = next(self.gen)
        except StopIteration:
            self.playing = False
            self.finished = True
            self.sorted_set = set(range(len(self.data)))
            self.pivot_set.clear()
            self.highlight = {}
            self.active_range = None
            self.phase_text = "排序完成"
            self.current_step = "排序完成！"
            self.start_btn.config(text="重放")
            self.draw_bars()
            self.update_info()
            return True

        self.history.append(self._snapshot())
        self.step_count += 1
        self.apply_action(action)
        if redraw:
            self.draw_bars()
            self.update_info()
        return False

    def apply_action(self, action):
        """把一个排序动作翻译成颜色高亮与计数。"""
        t = action["type"]
        if t != "unmark_pivot":
            self.highlight = {}

        if t == "compare":
            i, j = action["i"], action["j"]
            self.compare_count += 1
            self.highlight[i] = COLOR_COMPARE
            self.highlight[j] = COLOR_COMPARE
            self.current_step = f"比较：a[{i}]={self.data[i]} 与 a[{j}]={self.data[j]}"

        elif t == "compare_val":
            i, val = action["i"], action["value"]
            self.compare_count += 1
            self.highlight[i] = COLOR_COMPARE
            self.current_step = f"比较：a[{i}]={self.data[i]} 与 key={val}"

        elif t == "compare_virtual":
            i, j = action["i"], action["j"]
            self.compare_count += 1
            self.highlight[i] = COLOR_COMPARE
            self.highlight[j] = COLOR_COMPARE
            self.current_step = f"归并比较：L={action['va']} 与 R={action['vb']}"

        elif t == "scan":
            i = action["i"]
            self.highlight[i] = COLOR_SCAN
            self.current_step = action.get("note", f"扫描：a[{i}]={self.data[i]}")

        elif t == "swap":
            i, j = action["i"], action["j"]
            self.swap_count += 1
            self.highlight[i] = COLOR_SWAP
            self.highlight[j] = COLOR_SWAP
            self.current_step = f"交换：a[{i}] ↔ a[{j}]"

        elif t == "overwrite":
            i = action["i"]
            self.write_count += 1
            self.highlight[i] = COLOR_SWAP
            self.current_step = f"写入：a[{i}] = {action['value']}"

        elif t == "pivot":
            i = action["i"]
            self.pivot_set.add(i)
            self.current_step = f"标记基准/极值：a[{i}] = {self.data[i]}"

        elif t == "unmark_pivot":
            self.pivot_set.discard(action["i"])
            self.current_step = f"取消基准/极值标记：a[{action['i']}]"

        elif t == "range":
            self.active_range = (action["lo"], action["hi"])
            self.current_step = f"工作区间：[{action['lo']}, {action['hi']}]"

        elif t == "phase":
            self.phase_text = action["label"]
            self.current_step = f"阶段：{action['label']}"

        elif t == "mark_sorted":
            i = action["i"]
            self.sorted_set.add(i)
            self.current_step = f"位置 {i} 已就位"

        elif t == "mark_sorted_range":
            for k in range(action["lo"], action["hi"] + 1):
                self.sorted_set.add(k)
            self.current_step = f"区间 [{action['lo']}, {action['hi']}] 全部就位"

    def update_info(self):
        algo = self.algo_var.get()
        info = ALGO_INFO.get(algo, "")
        self.phase_lbl.config(text=f"阶段：{self.phase_text}")
        self.algo_desc_lbl.config(text=f"【{algo}】 {info}")
        self.info_lbl.config(
            text=(
                f"步数：{self.step_count}    比较：{self.compare_count}    "
                f"交换：{self.swap_count}    写入：{self.write_count}    | {self.current_step}"
            )
        )


def main():
    try:
        import ctypes
        ctypes.windll.shcore.SetProcessDpiAwareness(1)
    except Exception:
        pass
    root = tk.Tk()
    app = SortVisualizer(root)
    root.bind("<Configure>", lambda e: app.draw_bars() if e.widget == root else None)
    root.mainloop()


if __name__ == "__main__":
    main()
