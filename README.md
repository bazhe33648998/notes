<div align="center">

# 📚 notes

学习笔记归档仓。一个主题一个目录，文件名带日期，写完就归档——不追求完整，只求下次能快速找回来。

![License](https://img.shields.io/badge/license-MIT-green?style=flat-square)

</div>

## 📑 索引

### 🐍 python

| 笔记 | 状态 |
| --- | --- |
| [Python 基础速查：类型、推导式、切片、虚拟环境](./python/2026-12-14-python-basics.md) | 🌿 可用 |

### 🔧 tools

| 笔记 | 状态 |
| --- | --- |
| [Git 常用命令速查：看 / 改 / 发 / 救](./tools/2026-12-14-git-cheatsheet.md) | 🌿 可用 |

> 状态图例：🌱 草稿 · 🌿 可用 · 🌳 已沉淀

## ✏️ 写一篇新笔记

用仓库自带脚本生成骨架（自动带当天日期和模板）：

```bash
python3 scripts/new_note.py python "虚拟环境与依赖管理"
# 已创建：python/2026-12-14-虚拟环境与依赖管理.md
```

手写也可以，直接拿 [templates/note-template.md](./templates/note-template.md) 当骨架。

## 📐 约定

| 项目 | 规则 |
| --- | --- |
| 目录 | 按主题分：`python/`、`tools/`、`reading/` … |
| 文件名 | `YYYY-MM-DD-主题.md`，方便排序 |
| 开头 | 一行「一句话总结」+ 日期 + 来源 |
| 结尾 | 记下「待验证 / 下一次要看」的遗留问题 |

## 📁 目录结构

```
notes/
├── python/                    # Python 笔记
├── tools/                     # 工具、命令速查
├── templates/note-template.md # 统一模板
├── scripts/new_note.py        # 新建笔记脚本
└── README.md                  # 本索引
```

## 📄 许可证

[MIT](./LICENSE) © 2026 bazhe33648998
