# Python 基础速查

> **一句话总结**：把日常写 Python 最容易忘的类型细节、推导式和虚拟环境命令汇在一页里。

- 日期：2026-12-14
- 主题：Python
- 来源：官方文档 + 自己实践
- 状态：🌿 可用

## 1. 可变与不可变

| 类型 | 可变 | 典型坑 |
| --- | --- | --- |
| `int` / `float` / `str` / `tuple` | 否 | 修改会生成新对象 |
| `list` / `dict` / `set` | 是 | 默认参数用 `[]` 共享同一份 |

```python
# 错的：默认值只创建一次，多次调用会累加
def bad(item, box=[]):
    box.append(item)
    return box

# 对的
def good(item, box=None):
    box = [] if box is None else box
    box.append(item)
    return box
```

## 2. 推导式

```python
nums = [1, 2, 3, 4]

[x * 2 for x in nums if x % 2 == 0]   # [4, 8]
{x: x * x for x in nums}              # 字典
{x % 3 for x in nums}                 # 集合，自动去重

# 生成器：大数据量不占内存
sum(x * x for x in range(1_000_000))
```

> 推导式超一两层嵌套就该拆成循环，可读性比短更重要。

## 3. 切片与解包

```python
s = "abcdef"
s[::-1]        # 'fedcba'
s[1:4]         # 'bcd'

first, *middle, last = [1, 2, 3, 4]
# first=1, middle=[2, 3], last=4
```

## 4. 虚拟环境

```bash
python3 -m venv .venv          # 创建
source .venv/bin/activate      # macOS / Linux 启用
.venv\Scripts\activate         # Windows 启用
deactivate                     # 退出

pip freeze > requirements.txt  # 导出依赖
pip install -r requirements.txt # 重装依赖
```

## 5. 常用标准库

| 需求 | 模块 |
| --- | --- |
| 路径拼接 | `pathlib.Path` |
| 日期时间 | `datetime` |
| 正则 | `re` |
| 命令行参数 | `argparse` |
| 随机 | `random` / `secrets`（密码用后者） |

## 踩过的坑

- `list.sort()` 就地排序返回 `None`，想要新列表用 `sorted()`
- 浅拷贝 `copy.copy()` 不会复制内层可变对象，嵌套结构用 `deepcopy()`

## 待验证 / 下一次要看

- [ ] `dataclasses` 与 `pydantic` 在参数校验场景的取舍
- [ ] `asyncio` 并发与线程池的适用边界
