# 团队协作与合并冲突演练记录

> 本文档记录本项目使用 Git + GitHub 进行团队协作的全过程，重点说明一次**人为制造并手动解决**的合并冲突，作为课程要求的协作能力证明。

## 一、协作方式

- 远程仓库：`https://github.com/CNM-CNM66/computer-intro`
- 主分支：`main`，受保护，所有改动必须通过 Pull Request 合入
- 开发分支：每个功能单独拉分支，命名规则 `feature/<功能名>`
- 提交信息规范：`类型: 简要说明`，类型包括 `init`、`docs`、`feat`、`fix`、`merge`

## 二、分支与 PR 记录

| 分支名 | 提交内容 | PR 编号 | 状态 |
| --- | --- | --- | --- |
| feature/doc-requirement | 需求与设计文档初稿 | #1 | 已合并 |
| feature/ai-log | AI 提示词记录 + README | #2 | 已合并 |
| feature/src-code | 主程序与界面截图 | #3 | 已合并 |
| feature/conflict-a | 组员A 补充版本记录 | #4 | 已合并 |
| feature/conflict-b | 组员B 补充版本记录 | #5 | 冲突后手动解决并合并 |

## 三、合并冲突演练

### 3.1 冲突产生的原因

两位组员在同一时间段、从同一个 main 分支基线出发，各自修改了 README.md 末尾的「版本记录」段落：

- 组员A（`feature/conflict-a`）：记录转换精度说明
- 组员B（`feature/conflict-b`）：记录界面字体与配色优化

Git 的三方合并算法以共同祖先为基准比较两边的改动。当两边的改动落在**同一文件的相邻同一行区域**时，Git 无法判断应该保留哪一份，于是停止自动合并，把决定权交给人，这就是合并冲突。

### 3.2 冲突的产生过程

1. 先合并组员A的 PR #4，main 分支的 README.md 末尾变为 A 的版本；
2. 再创建组员B的 PR #5，GitHub 检测到 B 分支与 main 在 README.md 上存在冲突，PR 页面提示：

   > This branch has conflicts that must be resolved

   截图见：`../screenshots/conflict-1.png`

3. 在本地把 main 合并进 B 分支，命令行报出冲突：

   ```
   Auto-merging README.md
   CONFLICT (content): Merge conflict in README.md
   Automatic merge failed; fix conflicts and then commit the result.
   ```

   此时终端提示行显示 `(feature/conflict-b|MERGING)`，`git status` 中 README.md 标记为 `both modified`。

### 3.3 冲突标记的含义

打开 README.md 后，冲突区域被 Git 插入了三种标记：

```
<<<<<<< HEAD
（当前分支 B 的内容）
=======
（要合入的 main 分支中 A 的内容）
>>>>>>> 52bcfb0...
```

- `<<<<<<< HEAD` 到 `=======` 之间：当前所在分支的版本
- `=======` 到 `>>>>>>>` 之间：被合入分支的版本

截图见：`../screenshots/conflict-2.png`

### 3.4 解决过程

1. **人工判断**：两边内容都不是错误，只是两人从不同角度补充了同一个版本记录，属于"两边都要保留"的情况；
2. **编辑文件**：删除 `<<<<<<<`、`=======`、`>>>>>>>` 三行标记，把两边内容整理成统一的列表格式；
3. **确认无残留**：用 `grep -n "<<<<<<<" README.md` 检查，无输出说明标记已清理干净；
4. **提交合并结果**：

   ```bash
   git add README.md
   git commit -m "merge: 解决README版本记录的合并冲突（保留A与B双方内容）"
   git push origin feature/conflict-b
   ```

5. **推送后**：PR #5 的冲突提示消失，页面恢复可合并状态，点击 Merge 完成合并。

冲突解决后的最终内容：

```markdown
## 版本记录

- v1.0（2026-12-12）：组员A 补充了转换精度说明，最大支持 10^18。
- v1.0（2026-12-12）：组员B 优化了界面字体与配色方案。
```

### 3.5 关键命令汇总

| 命令 | 作用 |
| --- | --- |
| `git checkout -b feature/xxx` | 从当前分支拉出新开发分支 |
| `git pull origin main` | 把远程 main 的最新提交合入当前分支 |
| `git status` | 查看冲突文件与工作区状态 |
| `git add <文件>` | 标记冲突已解决 |
| `git commit -m "merge: ..."` | 完成一次合并提交 |
| `grep -n "<<<<<<<" <文件>` | 检查冲突标记是否清理干净 |

## 四、经验总结

1. **冲突不可怕，可怕的是不知道冲突标记的含义**。只要理解 `<<<<<<<`、`=======`、`>>>>>>>` 三段分别代表哪一方，就能判断该保留什么。
2. **冲突的正确处理不是"选一边"**，而是理解两边意图后给出一个语义正确的结果；本项目两边内容都有效，因此合并保留。
3. **频繁拉取 main 能减少冲突规模**。分支存在时间越长、改动越多，冲突范围越大。
4. **冲突解决后必须本地跑一遍**，确认文件没有语法或格式残留，再提交推送。
5. **PR 页面能提前发现冲突**，GitHub 会直接提示 `This branch has conflicts that must be resolved`，这时就该先同步 main，而不是硬合并。
张孝祥：负责文档整理、提交 PR、冲突演练