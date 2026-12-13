"""根据模板新建一篇带日期的笔记。

用法：
    python3 scripts/new_note.py <主题目录> <笔记标题>
    python3 scripts/new_note.py python "虚拟环境与依赖管理"

会在 <主题目录>/YYYY-MM-DD-标题.md 生成文件，模板取 templates/note-template.md。
"""

from __future__ import annotations

import re
import sys
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TEMPLATE = ROOT / "templates" / "note-template.md"


def slugify(title: str) -> str:
    """把标题变成可当文件名的形式：保留汉字字母数字，其余转连字符。"""
    slug = re.sub(r"[^\w\u4e00-\u9fff]+", "-", title.strip())
    return re.sub(r"-{2,}", "-", slug).strip("-").lower()


def main(argv: list[str]) -> int:
    if len(argv) != 3:
        print(__doc__)
        return 1

    topic, title = argv[1].strip("/"), argv[2].strip()
    if not title:
        print("笔记标题不能为空")
        return 1

    if not TEMPLATE.exists():
        print(f"找不到模板：{TEMPLATE}")
        return 1

    today = date.today().isoformat()
    target_dir = ROOT / topic
    target_dir.mkdir(parents=True, exist_ok=True)
    target = target_dir / f"{today}-{slugify(title)}.md"

    if target.exists():
        print(f"已存在，未覆盖：{target.relative_to(ROOT)}")
        return 1

    body = TEMPLATE.read_text(encoding="utf-8")
    body = body.replace("# 笔记标题", f"# {title}", 1).replace("YYYY-MM-DD", today, 1)
    target.write_text(body, encoding="utf-8")

    print(f"已创建：{target.relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
