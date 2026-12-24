# Git 团队协作、分支合并与冲突解决记录

> 说明：由于本次作业要求直接提交文件，本文件汇总了仓库 `.git` 中真实存在的分支、Pull Request（PR）、合并提交以及**一次真实的合并冲突解决全过程**。
> 完整导出的原始 Git 日志请参阅同目录下的 [git_log.txt](git_log.txt)；若提交的是本地打包的完整仓库压缩包，根目录隐藏文件夹 `.git/` 中也保留了全部可验证的提交对象。

- **代码托管仓库**：https://github.com/chuchuan000/sort-visualizer
- **默认主分支**：`main`
- **本地验证命令**：`git log --all --graph --oneline` / `git show bcdfb6e`

---

## 一、合并与关键提交汇总（按真实 Git 历史记录）

> 注：下表“Git 提交者”严格照录真实 commit metadata 中的 `author.name`，不做任何修改或伪造；6 位成员的项目分工请参阅 [README.md](README.md) 第六节。

| 序号 | 提交 / 合并哈希 | 日期 | Git 提交者 | 分支 / Pull Request | 改动说明 |
|---|---|---|---|---|---|
| 1 | `d2cc5fc` | 2026-11-05 | `chuchuan000` | `main` | Initial commit：初始化 `README.md` 与 `.gitignore` |
| 2 | `2b3d0e0` | 2026-11-06 | `chuchuan000` | **PR #1** `docs/feature-proposal` → `main` | 合并项目需求与设计文档 `Project_Requirements_and_Design.md` 及参考示意图 `docs/images/reference.jpg` |
| 3 | `b67a6fc` | 2026-11-06 | `chuchuan000` | `main` | 提交排序算法可视化初版（`index.html` + Python 桌面版） |
| 4 | `66ea8a8` | 2026-12-16 | `chuchuan000` | **PR #2** `docs/feature-proposal` → `main` | 审查并合并 `ZLSZJMZHHZ` 提交的分工表补充（`3c641ad`） |
| 5 | `2e7ae4f` | 2026-12-16 | `sort-visualizer-dev` | `main` | 扩充至 10 种排序算法，修复边界 Bug，新增对比模式与算法全览弹窗 |
| 6 | `13c8bc3` | 2026-12-16 | `sort-visualizer-dev` | `main` | 网页版 DOM/回流/Canvas 性能优化（保留赛博 HUD 视觉特效） |
| 7 | `4d0378c` | 2026-12-16 | `sort-visualizer-dev` | `main` | 新增 `AI_Prompts_Log.md`、3 张高清运行截图、审核修改记录与新版 `README.md` |
| 8 | `88df0d6` | 2026-12-16 | `sort-visualizer-dev` | `main` | 更新 6 人一人一岗分工表至 `README.md` 与设计文档 |
| 9 | `6532b7b` | 2026-12-17 | `Tianqilin` | **PR #3** `feature/docs-notes` → `main` | 合并 `dc93939`：在 `README.md` 末尾新增课堂演示提示 |
| 10 | `0244409` | 2026-12-17 | `Tianqilin` | **PR #4** `feature/docs-animation-polish` → `main` | 合并 4 个提交（`5b5e818`、`e17a3f9`、`3c412f9`、`e0418ee`）：课堂演示指南、截图清单与大数据量渲染/完成动画优化 |
| 11 | `1c99ccf` | 2026-12-24 | `sort-visualizer-dev` | `main` | 终审代码修复：`radix_sort` 兼容负数、Tkinter 初始宽高与批量渲染、网页端对比模式对齐回退/平局徽章与横幅计时器清理 |
| 12 | `9117873` | 2026-12-24 | `sort-visualizer-dev` | `feature/unit-tests` → `main` | 合并 `7ca75f3`：新增零依赖单元测试 `tests/test_sorters.py`（5 组测试全通过） |
| 13 | `bcdfb6e` | 2026-12-24 | `sort-visualizer-dev` | **`feature/demo-tips` → `main`（解决冲突）** | 合并 `0a40547` 时与 PR #3 修改同一行触发真实内容冲突，手动解决 `<<<<<<< HEAD` 后保留双端提示并提交合并 |

> 终审文档定稿与 `git_log.txt` 导出提交位于 `bcdfb6e` 之后，可在 [git_log.txt](git_log.txt) 或本地 `git log --all --graph --oneline` 中直接查看。

---

## 二、真实分支合并拓扑图

以下拓扑为解决冲突提交 `bcdfb6e` 时的真实 `git log --all --graph` 输出：

```text
*   bcdfb6e | sort-visualizer-dev | 2026-12-24 | chore: resolve merge conflict in README.md keeping both demo tips
|\
| * 0a40547 | sort-visualizer-dev | 2026-12-24 | docs: add web version demo note in README
* |   9117873 | sort-visualizer-dev | 2026-12-24 | Merge branch 'feature/unit-tests' into main
|\ \
| * | 7ca75f3 | sort-visualizer-dev | 2026-12-24 | test: add unit tests for all 10 sorting algorithms
|/ /
* | 1c99ccf | sort-visualizer-dev | 2026-12-24 | fix: support negative ints in radix_sort, batch Tkinter ticks, fix compare-mode rewind sync and tie badge
* |   0244409 | Tianqilin | 2026-12-17 | Merge pull request #4 from chuchuan000/feature/docs-animation-polish
|\ \
| * | e0418ee | Tianqilin | 2026-12-17 | perf: simplify dense-data rendering and improve algorithm group hierarchy
| * | 3c412f9 | Tianqilin | 2026-12-17 | perf: reduce completion animation cost for large arrays
| * | e17a3f9 | Tianqilin | 2026-12-17 | perf: defer playback first frame and completion effects
| * | 5b5e818 | Tianqilin | 2026-12-17 | docs: add classroom demo guide and screenshot checklist
|/ /
* |   6532b7b | Tianqilin | 2026-12-17 | Merge pull request #3 from chuchuan000/feature/docs-notes
|\ \
| |/
|/|
| * dc93939 | Tianqilin | 2026-12-17 | docs: add classroom demo tips in README
|/
* 88df0d6 | sort-visualizer-dev | 2026-12-16 | docs: assign individual roles and responsibilities for all 6 team members
* 4d0378c | sort-visualizer-dev | 2026-12-16 | docs: add AI_Prompts_Log, runtime screenshots, review history, and polish README
* 13c8bc3 | sort-visualizer-dev | 2026-12-16 | perf: reduce DOM thrashing, layout reflow, and canvas draw overhead while preserving visual effects
* 2e7ae4f | sort-visualizer-dev | 2026-12-16 | feat: expand to 10 sorting algorithms, fix edge cases, add compare mode and overview modal
*   66ea8a8 | chuchuan000 | 2026-12-16 | Merge pull request #2 from chuchuan000/docs/feature-proposal
|\
| * 3c641ad | ZLSZJMZHHZ | 2026-12-03 | docs:补充分工表
|/
* b67a6fc | chuchuan000 | 2026-11-06 | feat: 排序算法可视化初版（网页版 index.html + Python 备用版）
*   2b3d0e0 | chuchuan000 | 2026-11-06 | Merge pull request #1 from chuchuan000/docs/feature-proposal
|\
| * 7fdc50d | chuchuan000 | 2026-11-06 | docs: add project requirements and design with reference image
|/
* d2cc5fc | chuchuan000 | 2026-11-05 | Initial commit
```

---

## 三、合并冲突制造与解决实录

### 1. 冲突成因

- 分支 `feature/docs-notes`（已在 **PR #3** `6532b7b` 合入 `main`）在 `README.md` 末尾新增了一行桌面端演示提示。
- 分支 `feature/demo-tips`（基于 PR #3 合入前的提交 `88df0d6` 创建，提交 `0a40547`）在同一位置新增了一行网页端演示环境说明。
- 在 `main` 上执行 `git merge feature/demo-tips` 时，两个分支同时修改了 `README.md` 文件末尾的同一位置，真实触发内容冲突。

### 2. Git 终端冲突原始输出

```text
Auto-merging README.md
CONFLICT (content): Merge conflict in README.md
Automatic merge failed; fix conflicts and then commit the result.
```

（命令退出码：`1`）

### 3. `README.md` 原始冲突标记摘录

```markdown
<<<<<<< HEAD
> **课堂演示提示**：演示前请确认本地已安装 Python 3.8+，优先运行 `python main.py` 展示桌面端。
=======
> **演示环境说明**：网页版可直接双击 index.html 打开，支持双算法对比与自定义数组。
>>>>>>> feature/demo-tips
```

### 4. 人工协商与解决方案

1. 识别 `<<<<<<< HEAD`、`=======`、`>>>>>>> feature/demo-tips` 三段冲突标记。
2. 保留**桌面端与网页端两条有效提示**（不丢弃任意一方内容），删除所有冲突标记，并补齐 `` `index.html` `` 的行内代码反引号格式。
3. 执行 `git add README.md` 与 `git commit -m "chore: resolve merge conflict in README.md keeping both demo tips"`，生成合并提交 **`bcdfb6e`**。
4. 在随后的文档定稿提交中，将这两条演示提示统一归位至 `README.md` 的「课堂演示建议」小节下，使「开源协议」章节保持结构整洁。

### 5. 解决后的内容（对应提交 `bcdfb6e`）

```markdown
> **课堂演示提示**：演示前请确认本地已安装 Python 3.8+，优先运行 `python main.py` 展示桌面端。
> **演示环境说明**：网页版可直接双击 `index.html` 打开，支持双算法对比与自定义数组。
```

---

## 四、团队协作规范说明

- 所有功能开发与文档变更均采用分支隔离（`docs/feature-proposal`、`feature/docs-notes`、`feature/docs-animation-polish`、`feature/unit-tests`、`feature/demo-tips`）。
- 提交信息遵循 Conventional Commits 风格（`feat:`、`fix:`、`perf:`、`docs:`、`test:`、`chore:`）。
- 本次最终离线压缩包直接打包自本地 Git 仓库，保留了 `.git/` 完整历史并额外导出 [git_log.txt](git_log.txt) 便于无需命令行直接查阅。
