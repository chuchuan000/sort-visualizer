# sort-visualizer

计算机基础概念可视化：**经典排序算法演示器**（支持 **Python Tkinter 桌面版 `main.py`** 与 **网页交互实验室 `index.html`** 双端同步演示）。

- **代码托管仓库**：https://github.com/chuchuan000/sort-visualizer
- **核心文档导航**：[需求与设计文档](Project_Requirements_and_Design.md) ｜ [AI 编程记录](AI_Prompts_Log.md) ｜ [Git 协作与冲突实录](Git_Collaboration_Log.md) ｜ [导出提交日志](git_log.txt)

---

## 一、运行效果图

### 1. Python Tkinter 桌面版（课堂演示标准版）

![Python 桌面版演示截图](docs/images/desktop-demo.png)

### 2. 网页版：单算法精讲模式

![网页版单算法演示截图](docs/images/web-single.png)

### 3. 网页版：双算法同台对比模式

![网页版双算法对比截图](docs/images/web-compare.png)

---

## 二、支持的 10 种经典排序算法

| 分类 | 算法 | 最好时间 | 平均时间 | 最坏时间 | 空间复杂度 | 稳定性 |
|---|---|---|---|---|---|---|
| 基础比较 | **冒泡排序**（含提前退出优化） | O(n) | O(n²) | O(n²) | O(1) | 稳定 |
| 基础比较 | **鸡尾酒排序**（双向冒泡） | O(n) | O(n²) | O(n²) | O(1) | 稳定 |
| 基础比较 | **选择排序**（实时极值追踪） | O(n²) | O(n²) | O(n²) | O(1) | 不稳定 |
| 基础比较 | **插入排序** | O(n) | O(n²) | O(n²) | O(1) | 稳定 |
| 高效进阶 | **希尔排序**（缩小增量） | O(n log n) | O(n^1.3) | O(n²) | O(1) | 不稳定 |
| 高效进阶 | **归并排序**（分治归并） | O(n log n) | O(n log n) | O(n log n) | O(n) | 稳定 |
| 高效进阶 | **快速排序**（Lomuto 分区） | O(n log n) | O(n log n) | O(n²) | O(log n) | 不稳定 |
| 高效进阶 | **堆排序**（大顶堆） | O(n log n) | O(n log n) | O(n log n) | O(1) | 不稳定 |
| 非比较 | **计数排序** | O(n + k) | O(n + k) | O(n + k) | O(n + k) | 稳定 |
| 非比较 | **基数排序**（LSD 低位优先） | O(d(n+k)) | O(d(n+k)) | O(d(n+k)) | O(n + k) | 稳定 |

---

## 三、核心功能特性

- **算法与界面生成器解耦**：[sorters.py](sorters.py) 通过 Python `yield` 产出细粒度动作字典（比较、扫描、交换、写入、基准、工作区间、阶段提示、就位），便于控制播放、暂停、单步与回退；`radix_sort` 已兼容含负数整数输入。
- **双模式网页可视化（[index.html](index.html)）**：
  - **单算法精讲**：伪代码逐行高亮、复杂度档案、`CMP / SWAP / WRITE / STEP` 指标条、工作区间指示条、激光连线与 Web Audio 音高反馈，大数据量（`n > 48`）自动启用轻量渲染模式。
  - **⚔️ 双算法对比模式**：同一初始序列下左右分屏同步运行两种算法，实时统计并显示先完工徽章或 `🏆 平局` 提示；回退时按全局步数对齐。
  - **📊 算法全览弹窗**：一键横向对比 10 种算法复杂度并点击切换。
- **多样化数据与完整回放控制**：支持随机分布、近乎有序、完全逆序、大量重复、山峰分布以及自定义数组输入（网页版，3～80 个 `1~999` 整数），支持**开始 / 暂停 / 单步 / 上一步（排序完成后亦可回退）/ 重置**与快捷键（`Space`、`→`、`←`、`R`、`Esc`）。
- **零依赖单元测试**：[tests/test_sorters.py](tests/test_sorters.py) 使用标准库 `unittest` 覆盖全部 10 种算法的边界场景、动作回放一致性、非比较排序零比较校验与提前退出校验。

---

## 四、安装与运行步骤

### 环境要求

- **Python 桌面版**：Python 3.8+（仅依赖标准库 `tkinter`，无需额外安装第三方库）。
- **网页版**：任意现代浏览器（Chrome / Edge / Firefox）。

### 运行与测试方式

1. **克隆仓库到本地**
   ```bash
   git clone https://github.com/chuchuan000/sort-visualizer.git
   cd sort-visualizer
   ```
2. **运行 Python Tkinter 桌面版**
   ```bash
   python main.py
   ```
3. **运行 10 种排序算法单元测试**
   ```bash
   python -m unittest discover -s tests -v
   ```
4. **运行网页交互版**
   - 直接在浏览器中打开仓库根目录下的 `index.html`，或运行本地静态服务后访问：
   ```bash
   python -m http.server 8080
   ```

### 课堂演示建议

> **课堂演示提示**：演示前请确认本地已安装 Python 3.8+，优先运行 `python main.py` 展示桌面端。
> **演示环境说明**：网页版可直接双击 `index.html` 打开，支持双算法对比与自定义数组。

1. **演示前检查**
   - 确认 Python 版本为 3.8 或更高，且桌面版可以正常导入 `tkinter`；若当前环境缺少 Tcl/Tk，可直接使用网页版完成演示。
   - 提前打开 `index.html`，确认浏览器可以正常加载本地页面，并准备好随机数据、逆序数据和自定义数组三组示例。
   - 若使用本地静态服务，可在仓库根目录执行 `python -m http.server 8080`，然后访问 `http://localhost:8080`。

2. **推荐演示节奏**
   - 先用冒泡排序展示比较、交换、提前退出和有序区形成的过程。
   - 再用插入排序或选择排序对比“移动/交换次数”和稳定性质。
   - 最后切换到快速排序、归并排序或双算法对比模式，说明平均时间复杂度差异。
   - 讲解时可使用单步执行和回退，把当前比较下标、交换动作、工作区间和伪代码高亮对应起来。

3. **快捷键与回放控制**
   - `Space`：开始或暂停。
   - `→`：单步执行。
   - `←`：回退上一步；排序完成后仍可回退查看过程。
   - `R`：重置当前演示。
   - `Esc`：关闭算法全览弹窗（网页版）。

4. **截图采集清单**
   - 桌面版主界面与运行中的柱状图。
   - 网页版单算法精讲模式，包含伪代码、复杂度信息和统计指标。
   - 网页版双算法对比模式，包含左右分屏、进度和完成徽章。
   - 算法全览弹窗或自定义数组输入界面。
   - 截图建议使用相同浏览器缩放比例和数据规模，避免不同图片中的柱体数量、字号和窗口尺寸差异过大。

---

## 五、项目文件结构

```text
sort-visualizer/
├── main.py                            # 桌面版程序入口
├── app.py                             # Tkinter UI 界面、动画调度与事件处理
├── sorters.py                         # 10 种经典排序算法生成器实现
├── index.html                         # 网页交互可视化实验室（单文件零依赖）
├── tests/
│   └── test_sorters.py                # 10 种排序算法 unittest 边界与回放测试
├── Project_Requirements_and_Design.md # 项目需求分析、架构设计与审核修改记录
├── AI_Prompts_Log.md                  # AI 结对编程与 Vibe Coding 调优记录
├── Git_Collaboration_Log.md           # Git 分支合并、PR 汇总与冲突解决实录
├── git_log.txt                        # 导出的完整 Git 提交历史与分支拓扑文本
├── docs/images/                       # 设计参考图与软件运行高清截图
└── LICENSE                            # MIT 开源许可证
```

---

## 六、团队分工与贡献者

| 成员 | 角色 | 负责模块与主要贡献 |
|---|---|---|
| 赵锡增 (`ZLSZJMZHHZ`) | 组长 / 项目负责人 | 仓库初始化、PR 代码审查、分支合并、合并冲突解决与进度统筹 |
| 郭朝奇 (`chuchuan000`) | 核心开发工程师 | `sorters.py` 10 种排序算法生成器、`app.py` 桌面端、`index.html` 网页实验室与性能调优 |
| 王泽州 (`wzzzz666`) | 交互与需求文档工程师 | 事件与快捷键交互测试、`Project_Requirements_and_Design.md` 编写与维护 |
| 陈浩宇 | 测试与 AI 记录工程师 | 排序边界测试用例验证（`tests/test_sorters.py`）、`AI_Prompts_Log.md` 提示词与纠错过程整理 |
| 周琦轩 | 文档与视觉资源工程师 | 运行高清截图采集、算法复杂度核对与 `README.md` 图文维护 |
| 李奥丰 | 演示与协作演练工程师 | 课堂运行环境检查、Git 分支冲突演练及答辩演示准备 |

---

## 七、开源协议

本项目基于 **MIT License** 开源，完整条款请参阅仓库内的 [LICENSE](LICENSE) 文件。

---

## 八、Git 团队协作、合并与冲突解决记录

为方便离线直接审阅（无需跳转托管平台），下表列出仓库已执行的真实分支合并与 PR 记录；完整提交树、作者与冲突输出详见 [Git_Collaboration_Log.md](Git_Collaboration_Log.md) 与 [git_log.txt](git_log.txt)。

| 合并哈希 | 分支 / PR | Git 提交者 | 合并内容摘要 |
|---|---|---|---|
| `2b3d0e0` | **PR #1** `docs/feature-proposal` → `main` | `chuchuan000` | 合并初版需求设计文档与参考图 |
| `66ea8a8` | **PR #2** `docs/feature-proposal` → `main` | `chuchuan000` | 合并 `ZLSZJMZHHZ` 提交的团队分工表 |
| `6532b7b` | **PR #3** `feature/docs-notes` → `main` | `Tianqilin` | 新增课堂演示提示（与 `feature/demo-tips` 构成冲突基线） |
| `0244409` | **PR #4** `feature/docs-animation-polish` → `main` | `Tianqilin` | 新增演示清单/截图规范并优化大数据量渲染动画 |
| `9117873` | `feature/unit-tests` → `main` | `sort-visualizer-dev` | 合入 `tests/test_sorters.py` 单元测试 |
| `bcdfb6e` | **`feature/demo-tips` → `main`（冲突已解决）** | `sort-visualizer-dev` | 解决 `README.md` 末尾同一行并发修改引发的真实内容冲突，保留桌面端与网页端两条提示 |

**真实冲突处理摘要**（完整终端日志见 [Git_Collaboration_Log.md](Git_Collaboration_Log.md)）：

```text
Auto-merging README.md
CONFLICT (content): Merge conflict in README.md
Automatic merge failed; fix conflicts and then commit the result.
```

手动移除 `<<<<<<< HEAD`、`=======`、`>>>>>>> feature/demo-tips` 标记后保留双方提示并提交合并（commit `bcdfb6e`），随后归位至本文「课堂演示建议」小节以保持章节结构清晰。

---

## 九、测试与质量验证

| 验证维度 | 执行命令 / 环境 | 结果 |
|---|---|---|
| 算法单元测试 | `python -m unittest discover -s tests -v`（10 算法 × 10 边界用例，含负数、空数组、回放、零比较、提前退出） | **5/5 通过**（0.007s） |
| Python 桌面版冒烟测试 | Tkinter 自动化遍历 10 算法 × 5 分布 × 单步/回退/完成态回退/10 档批量渲染 | **通过**（`TKINTER_SMOKE_ALL_OK`） |
| 网页版浏览器回归 | 全 10 算法 UI 运行、对比模式平局徽章与同步回退、`size=64` 大数据量模式、自定义数组校验、全览弹窗 | **通过**（`ConsoleErrors: 0`） |
