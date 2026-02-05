# Scripts Usage Guide

[CN](./doc_CN.md)

`scripts/skills_index.py` ships with a tiny `SkillsIndexClient` that parses `skills-index.md` and exposes helper APIs for your apps or agents.

## Quick start

```python
from scripts.skills_index import SkillsIndexClient

client = SkillsIndexClient()
client.connect()  # defaults to https://github.com/hujiyo/skills-index

print(client.list_categories())
print(client.list_entries()[:2])
print(client.list_entries_by_category("Official Picks"))
print(client.search_entries("vibe"))
```

## Core APIs

- `connect(source: Optional[str] = None, force_refresh: bool = False)`  
  Load a remote/local index. Supports `owner/repo`, HTTP(S) URLs, or local `.md` files. Call with `force_refresh=True` to bypass cache.
- `list_categories() -> List[str]`  
  Returns every category name (sorted).
- `list_entries() -> List[dict]`  
  Returns all entries with repository, owner, name, subpath, category, and description fields.
- `list_entries_by_category(category: str)`  
  Case-insensitive filter for entries belonging to the specified category.
- `search_entries(keyword: str, category: Optional[str] = None)`  
  Fuzzy match within repository paths and descriptions, optionally scoped to one category.

## Notes

- Calling any API before `connect()` raises a helpful `RuntimeError`.
- You can call `connect()` multiple times to reload a different source; pass `force_refresh=True` to force re-downloads.
- Parsing failures or malformed entries raise `RuntimeError` so you can decide how to handle bad upstream data.
