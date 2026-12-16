# sort-visualizer

计算机基础概念可视化：**经典排序算法演示器**（支持 **Python Tkinter 桌面版 `main.py`** 与 **网页交互实验室 `index.html`** 双端同步演示）。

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

- **算法与界面生成器解耦**：[sorters.py](sorters.py) 通过 Python `yield` 产出细粒度动作字典（比较、扫描、交换、写入、基准、工作区间、阶段提示、就位），便于控制播放、暂停、单步与回退。
- **双模式网页可视化（[index.html](index.html)）**：
  - **单算法精讲**：伪代码逐行高亮、复杂度档案、`CMP / SWAP / WRITE / STEP` 指标条、工作区间指示条、激光连线与 Web Audio 音高反馈。
  - **⚔️ 双算法对比模式**：同一初始序列下左右分屏同步运行两种算法，实时统计并显示冠军完工徽章。
  - **📊 算法全览弹窗**：一键横向对比 10 种算法复杂度并点击切换。
- **多样化数据与完整回放控制**：支持随机分布、近乎有序、完全逆序、大量重复、山峰分布以及自定义数组输入（网页版），支持**开始 / 暂停 / 单步 / 上一步（排序完成后亦可回退）/ 重置**与快捷键（`Space`、`→`、`←`、`R`）。

---

## 四、安装与运行步骤

### 环境要求

- **Python 桌面版**：Python 3.8+（仅依赖标准库 `tkinter`，无需额外安装第三方库）。
- **网页版**：任意现代浏览器（Chrome / Edge / Firefox）。

### 运行方式

1. **克隆仓库到本地**
   ```bash
   git clone https://github.com/chuchuan000/sort-visualizer.git
   cd sort-visualizer
   ```
2. **运行 Python Tkinter 桌面版**
   ```bash
   python main.py
   ```
3. **运行网页交互版**
   - 直接在浏览器中打开仓库根目录下的 `index.html`，或运行本地静态服务后访问：
   ```bash
   python -m http.server 8080
   ```

---

## 五、项目文件结构

```text
sort-visualizer/
├── main.py                            # 桌面版程序入口
├── app.py                             # Tkinter UI 界面、动画调度与事件处理
├── sorters.py                         # 10 种经典排序算法生成器实现
├── index.html                         # 网页交互可视化实验室（单文件零依赖）
├── Project_Requirements_and_Design.md # 项目需求分析、架构设计与审核修改记录
├── AI_Prompts_Log.md                  # AI 结对编程与 Vibe Coding 调优记录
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
| 陈浩宇 | 测试与 AI 记录工程师 | 排序边界测试用例验证、`AI_Prompts_Log.md` 提示词与纠错过程整理 |
| 周琦轩 | 文档与视觉资源工程师 | 运行高清截图采集、算法复杂度核对与 `README.md` 图文维护 |
| 李奥丰 | 演示与协作演练工程师 | 课堂运行环境检查、Git 分支冲突演练及答辩演示准备 |

---

## 七、开源协议

本项目基于 **MIT License** 开源，完整条款请参阅仓库内的 [LICENSE](LICENSE) 文件。

> **课堂演示提示**：演示前请确认本地已安装 Python 3.8+，优先运行 `python main.py` 展示桌面端。
