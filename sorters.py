# -*- coding: utf-8 -*-
"""
排序算法模块（algorithms）。
每个排序算法都是一个生成器（generator），在关键步骤 yield 出动作字典，
供动画控制模块逐步渲染。这样算法逻辑与界面逻辑解耦，
也方便实现暂停、单步、上一步与调速。

动作字典格式：
    {"type": "compare",           "i": i, "j": j}            # 比较下标 i 与 j
    {"type": "compare_val",       "i": i, "value": v}        # 比较下标 i 与基准值 v
    {"type": "compare_virtual",   "i": i, "j": j, "va": a, "vb": b}  # 归并比较
    {"type": "scan",              "i": i, "note": text}      # 非比较扫描（计数/基数）
    {"type": "swap",              "i": i, "j": j}            # 交换下标 i 与 j
    {"type": "overwrite",         "i": i, "value": v}        # 将下标 i 写为 v
    {"type": "pivot",             "i": i}                    # 标记基准 / 极值 / key
    {"type": "unmark_pivot",      "i": i}                    # 取消基准标记
    {"type": "range",             "lo": lo, "hi": hi}        # 当前工作区间 [lo, hi]
    {"type": "phase",             "label": text}             # 当前算法阶段说明
    {"type": "mark_sorted",       "i": i}                    # 标记下标 i 已就位
    {"type": "mark_sorted_range", "lo": lo, "hi": hi}        # 标记区间 [lo, hi] 全部就位
"""


def bubble_sort(data):
    """冒泡排序（带提前退出优化）：相邻元素两两比较，较大者逐步冒泡到末尾。"""
    n = len(data)
    if n <= 1:
        if n == 1:
            yield {"type": "mark_sorted", "i": 0}
        return
    for i in range(n - 1):
        yield {"type": "range", "lo": 0, "hi": n - 1 - i}
        swapped = False
        for j in range(n - 1 - i):
            yield {"type": "compare", "i": j, "j": j + 1}
            if data[j] > data[j + 1]:
                data[j], data[j + 1] = data[j + 1], data[j]
                yield {"type": "swap", "i": j, "j": j + 1}
                swapped = True
        yield {"type": "mark_sorted", "i": n - 1 - i}
        if not swapped:
            yield {"type": "phase", "label": "已全部有序，提前结束"}
            yield {"type": "mark_sorted_range", "lo": 0, "hi": n - 2 - i}
            return
    yield {"type": "mark_sorted", "i": 0}


def cocktail_sort(data):
    """鸡尾酒排序（双向冒泡）：奇数轮向右推最大值，偶数轮向左推最小值。"""
    n = len(data)
    if n <= 1:
        if n == 1:
            yield {"type": "mark_sorted", "i": 0}
        return
    left, right = 0, n - 1
    while left < right:
        yield {"type": "range", "lo": left, "hi": right}
        yield {"type": "phase", "label": f"从左向右扫描 [{left}..{right}]"}
        swapped = False
        for i in range(left, right):
            yield {"type": "compare", "i": i, "j": i + 1}
            if data[i] > data[i + 1]:
                data[i], data[i + 1] = data[i + 1], data[i]
                yield {"type": "swap", "i": i, "j": i + 1}
                swapped = True
        yield {"type": "mark_sorted", "i": right}
        right -= 1
        if not swapped:
            yield {"type": "phase", "label": "已全部有序，提前结束"}
            yield {"type": "mark_sorted_range", "lo": left, "hi": right}
            return
        if left >= right:
            break
        yield {"type": "range", "lo": left, "hi": right}
        yield {"type": "phase", "label": f"从右向左扫描 [{left}..{right}]"}
        swapped = False
        for i in range(right, left, -1):
            yield {"type": "compare", "i": i - 1, "j": i}
            if data[i - 1] > data[i]:
                data[i - 1], data[i] = data[i], data[i - 1]
                yield {"type": "swap", "i": i - 1, "j": i}
                swapped = True
        yield {"type": "mark_sorted", "i": left}
        left += 1
        if not swapped:
            yield {"type": "phase", "label": "已全部有序，提前结束"}
            yield {"type": "mark_sorted_range", "lo": left, "hi": right}
            return
    if left == right:
        yield {"type": "mark_sorted", "i": left}


def selection_sort(data):
    """选择排序：每轮在未排序区选出最小值，放到前面。"""
    n = len(data)
    if n <= 1:
        if n == 1:
            yield {"type": "mark_sorted", "i": 0}
        return
    for i in range(n - 1):
        yield {"type": "range", "lo": i, "hi": n - 1}
        min_idx = i
        yield {"type": "pivot", "i": min_idx}
        for j in range(i + 1, n):
            yield {"type": "compare", "i": min_idx, "j": j}
            if data[j] < data[min_idx]:
                yield {"type": "unmark_pivot", "i": min_idx}
                min_idx = j
                yield {"type": "pivot", "i": min_idx}
        yield {"type": "unmark_pivot", "i": min_idx}
        if min_idx != i:
            data[i], data[min_idx] = data[min_idx], data[i]
            yield {"type": "swap", "i": i, "j": min_idx}
        yield {"type": "mark_sorted", "i": i}
    yield {"type": "mark_sorted", "i": n - 1}


def insertion_sort(data):
    """插入排序：提取 key 并把左侧大于 key 的元素右移，插入到正确位置。"""
    n = len(data)
    if n <= 1:
        if n == 1:
            yield {"type": "mark_sorted", "i": 0}
        return
    for i in range(1, n):
        key = data[i]
        yield {"type": "range", "lo": 0, "hi": i}
        yield {"type": "phase", "label": f"插入 key = {key}"}
        yield {"type": "pivot", "i": i}
        j = i - 1
        while j >= 0:
            yield {"type": "compare_val", "i": j, "value": key}
            if data[j] > key:
                data[j + 1] = data[j]
                yield {"type": "overwrite", "i": j + 1, "value": data[j]}
                j -= 1
            else:
                break
        yield {"type": "unmark_pivot", "i": i}
        if j + 1 != i:
            data[j + 1] = key
            yield {"type": "overwrite", "i": j + 1, "value": key}
    yield {"type": "mark_sorted_range", "lo": 0, "hi": n - 1}


def shell_sort(data):
    """希尔排序：按递减步长 gap 分组进行插入排序，逐步缩小增量至 1。"""
    n = len(data)
    if n <= 1:
        if n == 1:
            yield {"type": "mark_sorted", "i": 0}
        return
    gap = n // 2
    while gap > 0:
        yield {"type": "phase", "label": f"当前步长 gap = {gap}"}
        yield {"type": "range", "lo": 0, "hi": n - 1}
        for i in range(gap, n):
            key = data[i]
            yield {"type": "pivot", "i": i}
            j = i - gap
            while j >= 0:
                yield {"type": "compare_val", "i": j, "value": key}
                if data[j] > key:
                    data[j + gap] = data[j]
                    yield {"type": "overwrite", "i": j + gap, "value": data[j]}
                    j -= gap
                else:
                    break
            yield {"type": "unmark_pivot", "i": i}
            if j + gap != i:
                data[j + gap] = key
                yield {"type": "overwrite", "i": j + gap, "value": key}
        gap //= 2
    yield {"type": "mark_sorted_range", "lo": 0, "hi": n - 1}


def _merge_sort(data, lo, hi, total_n):
    """归并排序递归主体。"""
    if lo >= hi:
        return
    mid = (lo + hi) // 2
    yield from _merge_sort(data, lo, mid, total_n)
    yield from _merge_sort(data, mid + 1, hi, total_n)

    is_top = (lo == 0 and hi == total_n - 1)
    yield {"type": "range", "lo": lo, "hi": hi}
    yield {"type": "phase", "label": f"归并区间 [{lo}..{hi}]"}
    left_part = data[lo:mid + 1]
    right_part = data[mid + 1:hi + 1]
    i = j = 0
    k = lo
    while i < len(left_part) and j < len(right_part):
        yield {
            "type": "compare_virtual",
            "i": lo + i,
            "j": mid + 1 + j,
            "va": left_part[i],
            "vb": right_part[j],
        }
        if left_part[i] <= right_part[j]:
            data[k] = left_part[i]
            yield {"type": "overwrite", "i": k, "value": left_part[i]}
            i += 1
        else:
            data[k] = right_part[j]
            yield {"type": "overwrite", "i": k, "value": right_part[j]}
            j += 1
        if is_top:
            yield {"type": "mark_sorted", "i": k}
        k += 1
    while i < len(left_part):
        data[k] = left_part[i]
        yield {"type": "overwrite", "i": k, "value": left_part[i]}
        if is_top:
            yield {"type": "mark_sorted", "i": k}
        i += 1
        k += 1
    while j < len(right_part):
        data[k] = right_part[j]
        yield {"type": "overwrite", "i": k, "value": right_part[j]}
        if is_top:
            yield {"type": "mark_sorted", "i": k}
        j += 1
        k += 1


def merge_sort(data):
    """归并排序对外入口。"""
    n = len(data)
    if n <= 1:
        if n == 1:
            yield {"type": "mark_sorted", "i": 0}
        return
    yield from _merge_sort(data, 0, n - 1, n)


def _quick_sort(data, low, high):
    """快速排序递归主体（Lomuto 分区方案）。"""
    if low > high:
        return
    if low == high:
        yield {"type": "mark_sorted", "i": low}
        return
    yield {"type": "range", "lo": low, "hi": high}
    pivot = data[high]
    yield {"type": "phase", "label": f"基准 pivot={pivot} [{low}..{high}]"}
    yield {"type": "pivot", "i": high}
    i = low
    for j in range(low, high):
        yield {"type": "compare", "i": j, "j": high}
        if data[j] < pivot:
            if i != j:
                data[i], data[j] = data[j], data[i]
                yield {"type": "swap", "i": i, "j": j}
            i += 1
    yield {"type": "unmark_pivot", "i": high}
    if i != high:
        data[i], data[high] = data[high], data[i]
        yield {"type": "swap", "i": i, "j": high}
    yield {"type": "mark_sorted", "i": i}
    yield from _quick_sort(data, low, i - 1)
    yield from _quick_sort(data, i + 1, high)


def quick_sort(data):
    """快速排序对外入口。"""
    yield from _quick_sort(data, 0, len(data) - 1)


def heap_sort(data):
    """堆排序：先构建大顶堆，再逐个将堆顶最大值换到末尾并下沉调整。"""
    n = len(data)
    if n <= 1:
        if n == 1:
            yield {"type": "mark_sorted", "i": 0}
        return

    def sift_down(root, size):
        while True:
            largest = root
            left = 2 * root + 1
            right = 2 * root + 2
            if left < size:
                yield {"type": "compare", "i": left, "j": largest}
                if data[left] > data[largest]:
                    largest = left
            if right < size:
                yield {"type": "compare", "i": right, "j": largest}
                if data[right] > data[largest]:
                    largest = right
            if largest == root:
                break
            data[root], data[largest] = data[largest], data[root]
            yield {"type": "swap", "i": root, "j": largest}
            root = largest

    yield {"type": "phase", "label": "构建大顶堆"}
    yield {"type": "range", "lo": 0, "hi": n - 1}
    for i in range(n // 2 - 1, -1, -1):
        yield from sift_down(i, n)

    for end in range(n - 1, 0, -1):
        yield {"type": "range", "lo": 0, "hi": end}
        yield {"type": "phase", "label": f"提取堆顶最大值，剩余堆大小 {end}"}
        data[0], data[end] = data[end], data[0]
        yield {"type": "swap", "i": 0, "j": end}
        yield {"type": "mark_sorted", "i": end}
        yield from sift_down(0, end)
    yield {"type": "mark_sorted", "i": 0}


def counting_sort(data):
    """计数排序：非比较排序，统计各值频次后按顺序回写数组。"""
    n = len(data)
    if n <= 1:
        if n == 1:
            yield {"type": "mark_sorted", "i": 0}
        return
    yield {"type": "range", "lo": 0, "hi": n - 1}
    min_v = data[0]
    max_v = data[0]
    for i in range(n):
        yield {"type": "scan", "i": i, "note": f"扫描极值 a[{i}]={data[i]}"}
        if data[i] < min_v:
            min_v = data[i]
        if data[i] > max_v:
            max_v = data[i]

    span = max_v - min_v + 1
    count = [0] * span
    yield {"type": "phase", "label": f"统计频次 [{min_v}..{max_v}]"}
    for i in range(n):
        count[data[i] - min_v] += 1
        yield {"type": "scan", "i": i, "note": f"频次 count[{data[i]}] = {count[data[i] - min_v]}"}

    yield {"type": "phase", "label": "按计数顺序回写"}
    k = 0
    for offset in range(span):
        val = offset + min_v
        while count[offset] > 0:
            data[k] = val
            yield {"type": "overwrite", "i": k, "value": val}
            yield {"type": "mark_sorted", "i": k}
            count[offset] -= 1
            k += 1


def radix_sort(data):
    """基数排序（LSD 低位优先）：按个位、十位、百位依次分桶并收集（兼容含负数整数）。"""
    n = len(data)
    if n <= 1:
        if n == 1:
            yield {"type": "mark_sorted", "i": 0}
        return
    min_v = min(data)
    offset = -min_v if min_v < 0 else 0
    if offset:
        yield {"type": "phase", "label": f"含负数，执行非负偏移 (+{offset})"}
    max_shifted = max(x + offset for x in data)
    max_exp = 1
    while max_shifted // (max_exp * 10) > 0:
        max_exp *= 10

    exp = 1
    while True:
        is_last = (exp == max_exp)
        digit_name = {1: "个位", 10: "十位", 100: "百位"}.get(exp, f"×{exp}位")
        yield {"type": "range", "lo": 0, "hi": n - 1}
        yield {"type": "phase", "label": f"按{digit_name}分桶 (÷{exp})"}
        buckets = [[] for _ in range(10)]
        for i in range(n):
            d = ((data[i] + offset) // exp) % 10
            buckets[d].append(data[i])
            yield {"type": "scan", "i": i, "note": f"{digit_name}分配：{data[i]} → 桶[{d}]"}
        k = 0
        for b in buckets:
            for val in b:
                data[k] = val
                yield {"type": "overwrite", "i": k, "value": val}
                if is_last:
                    yield {"type": "mark_sorted", "i": k}
                k += 1
        if is_last:
            break
        exp *= 10


# 算法注册表：界面通过名称选择对应生成器
ALGORITHMS = {
    "冒泡排序": bubble_sort,
    "鸡尾酒排序": cocktail_sort,
    "选择排序": selection_sort,
    "插入排序": insertion_sort,
    "希尔排序": shell_sort,
    "归并排序": merge_sort,
    "快速排序": quick_sort,
    "堆排序": heap_sort,
    "计数排序": counting_sort,
    "基数排序": radix_sort,
}

# 各算法的复杂度与说明信息（用于界面展示）
ALGO_INFO = {
    "冒泡排序": "最好 O(n) / 平均 O(n^2) / 空间 O(1) / 稳定；带提前退出优化。",
    "鸡尾酒排序": "最好 O(n) / 平均 O(n^2) / 空间 O(1) / 稳定；双向冒泡扫描。",
    "选择排序": "最好 O(n^2) / 平均 O(n^2) / 空间 O(1) / 不稳定；每轮选最小值。",
    "插入排序": "最好 O(n) / 平均 O(n^2) / 空间 O(1) / 稳定；提取 key 插入有序区。",
    "希尔排序": "最好 O(n log n) / 平均 O(n^1.3) / 空间 O(1) / 不稳定；缩小增量分组插入。",
    "归并排序": "最好 O(n log n) / 最坏 O(n log n) / 空间 O(n) / 稳定；分治二分归并。",
    "快速排序": "平均 O(n log n) / 最坏 O(n^2) / 空间 O(log n) / 不稳定；选基准分区递归。",
    "堆排序": "最好 O(n log n) / 最坏 O(n log n) / 空间 O(1) / 不稳定；大顶堆逐个取最值。",
    "计数排序": "时间 O(n + k) / 空间 O(n + k) / 稳定；非比较排序，零比较统计回写。",
    "基数排序": "时间 O(d(n + k)) / 空间 O(n + k) / 稳定；非比较排序，按十进制低位分桶。",
}
