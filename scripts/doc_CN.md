# Scripts Usage Guide

`scripts/skills_index.py` 提供 `SkillsIndexClient`，用于解析和查询 `skills-index.md`。

## 快速开始

```python
from scripts.skills_index import SkillsIndexClient

client = SkillsIndexClient()
client.connect()  # 默认 https://github.com/hujiyo/skills-index

print(client.list_categories())
print(client.list_entries()[:2])
print(client.list_entries_by_category("官方精选"))
print(client.search_entries("vibe"))
```

## 核心 API

- `connect(source: Optional[str] = None, force_refresh: bool = False)`  
  连接远程/本地索引，支持 owner/repo、HTTP(S) 链接或本地 `.md` 文件。
- `list_categories()`  → `List[str]`  
  返回所有分类名称。
- `list_entries()`  → `List[dict]`  
  返回所有条目，包含仓库、owner、name、subpath、category、description。
- `list_entries_by_category(category: str)`  
  筛选指定分类条目（分类不区分大小写）。
- `search_entries(keyword: str, category: Optional[str] = None)`  
  模糊匹配仓库路径与简介，支持按分类限定。

## 备注

- 未先调用 `connect()` 会触发错误提示。
- `connect()` 可重复调用实现刷新；`force_refresh=True` 可忽略缓存。
- 解析错误或缺失条目会抛出 `RuntimeError`，方便调用者捕获。
