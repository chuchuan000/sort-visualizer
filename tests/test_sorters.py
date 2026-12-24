# -*- coding: utf-8 -*-
"""
10 种排序算法生成器单元测试（零第三方依赖，使用标准库 unittest）。
覆盖边界场景、排序正确性、动作流回放一致性、非比较排序零比较校验与提前退出校验。

运行方式：
    python -m unittest discover -s tests -v
"""
import random
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from sorters import ALGORITHMS, ALGO_INFO  # noqa: E402


def replay_actions(name, initial):
    """同步运行生成器并按动作字典独立回放，返回最终数组、回放数组与动作列表。"""
    data = list(initial)
    replayed = list(initial)
    actions = list(ALGORITHMS[name](data))
    for act in actions:
        t = act["type"]
        if t == "swap":
            i, j = act["i"], act["j"]
            replayed[i], replayed[j] = replayed[j], replayed[i]
        elif t == "overwrite":
            replayed[act["i"]] = act["value"]
    return data, replayed, actions


class TestSorters(unittest.TestCase):
    def setUp(self):
        rng = random.Random(20261224)
        self.cases = {
            "empty": [],
            "single": [42],
            "two_sorted": [1, 2],
            "two_reversed": [9, 3],
            "all_equal": [7, 7, 7, 7, 7],
            "already_sorted": list(range(1, 21)),
            "reversed": list(range(20, 0, -1)),
            "duplicates": [5, 1, 5, 3, 2, 1, 4, 3, 5, 2],
            "random_30": [rng.randint(1, 100) for _ in range(30)],
            "with_zero_and_neg": [-12, 0, 5, -3, 18, -12, 7, 0, 1],
        }

    def test_algo_registry_matches_info(self):
        self.assertEqual(len(ALGORITHMS), 10)
        self.assertEqual(set(ALGORITHMS.keys()), set(ALGO_INFO.keys()))

    def test_all_algorithms_correctness_and_replay(self):
        for name in ALGORITHMS:
            for case_name, arr in self.cases.items():
                with self.subTest(algo=name, case=case_name):
                    expected = sorted(arr)
                    data, replayed, actions = replay_actions(name, arr)
                    self.assertEqual(data, expected, f"{name} 原地排序结果错误 ({case_name})")
                    self.assertEqual(replayed, expected, f"{name} 动作回放结果错误 ({case_name})")
                    if len(arr) >= 1:
                        marked = set()
                        for act in actions:
                            if act["type"] == "mark_sorted":
                                marked.add(act["i"])
                            elif act["type"] == "mark_sorted_range":
                                marked.update(range(act["lo"], act["hi"] + 1))
                        self.assertEqual(marked, set(range(len(arr))), f"{name} 未标记全部元素就位")

    def test_non_comparison_sorts_have_zero_compares(self):
        sample = [34, 12, 99, 5, 12, 68, 0, 41]
        for name in ("计数排序", "基数排序"):
            with self.subTest(algo=name):
                _, _, actions = replay_actions(name, sample)
                cmp_actions = [
                    a for a in actions
                    if a["type"] in ("compare", "compare_val", "compare_virtual")
                ]
                self.assertEqual(len(cmp_actions), 0, f"{name} 不应产生比较动作")

    def test_early_exit_on_sorted_input(self):
        sorted_arr = list(range(1, 25))
        for name in ("冒泡排序", "鸡尾酒排序"):
            with self.subTest(algo=name):
                _, _, actions = replay_actions(name, sorted_arr)
                cmps = sum(1 for a in actions if a["type"] == "compare")
                swaps = sum(1 for a in actions if a["type"] == "swap")
                self.assertEqual(cmps, len(sorted_arr) - 1, f"{name} 未在首趟无交换时提前退出")
                self.assertEqual(swaps, 0)

    def test_no_self_swaps(self):
        sample = [64, 34, 25, 12, 22, 11, 90, 48, 22, 11]
        for name in ("选择排序", "快速排序", "冒泡排序", "鸡尾酒排序", "堆排序"):
            with self.subTest(algo=name):
                _, _, actions = replay_actions(name, sample)
                for act in actions:
                    if act["type"] == "swap":
                        self.assertNotEqual(act["i"], act["j"], f"{name} 存在无效自交换")


if __name__ == "__main__":
    unittest.main()
