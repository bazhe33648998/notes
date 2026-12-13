# Git 常用命令速查

> **一句话总结**：日常 90% 的场景都用得上的 Git 命令，按「看 / 改 / 发 / 救」分组。

- 日期：2026-12-14
- 主题：Git
- 来源：Pro Git + 实战
- 状态：🌿 可用

## 看：先搞清楚现在什么状态

```bash
git status -s          # 紧致看改动
git log --oneline -10  # 最近 10 条提交
git diff               # 未暂存的改动
git diff --staged      # 已暂存的改动
git blame 文件         # 每行是谁改的
```

## 改：提交与撤销

```bash
git add -p             # 逐块选择要暂存的内容（比 add . 干净）
git commit -m "feat: 说明"
git commit --amend     # 改上一条提交（仅限未推送）

git restore 文件       # 丢弃工作区改动
git restore --staged 文件  # 把文件从暂存区拿回来（不丢改动）
git reset --soft HEAD~1    # 撤销上次提交，改动回到暂存区
```

## 分支与合并

```bash
git switch -c feature/x    # 新建并切换
git switch main
git merge feature/x        # 合并到当前分支
git rebase main            # 把当前分支接到 main 后面（历史更干净）
git branch -d feature/x    # 合并后可安全删除
```

## 发：远程

```bash
git remote -v
git fetch --prune              # 拉取并清理已删的远程分支
git pull --rebase              # 拉取变基，避开无意义的 merge 提交
git push -u origin main        # 首次推送并建立追踪
```

## 救：出事了怎么办

| 场景 | 命令 |
| --- | --- |
| reflog 找丢失的提交 | `git reflog` → `git reset --hard <sha>` |
| 撤销已推送的提交 | `git revert <sha>`（生成反向提交，安全）|
| 暂存手头改动去切分支 | `git stash` / `git stash pop` |
| 只想拿某一条提交 | `git cherry-pick <sha>` |

## 踩过的坑

- `reset --hard` 会真的丢改动，动手前先 `git stash` 或确认 `reflog` 里能找到
- 已推送到公共分支的历史不要 `rebase`，用 `revert`

## 待验证 / 下一次要看

- [ ] `git worktree` 同时开两个分支干活的实践
- [ ] Commit message 规范（Conventional Commits）怎么落地到团队
