# Skills Index

一个实时可用的技能索引仓库，收录 Claude 生态及社区技能，方便任意项目直接复用或查询。当前索引包含：

- **官方与社区精选**：来自 anthropics/skills 以及 hujiyo/vibe-coding 等社区技能库。
- **Awesome 自动导入**：整合 ComposioHQ/awesome-claude-skills README，保持分类一致、描述完整。
- **机器可读格式**：全部条目遵循统一的 `skills-index.md` 规范，可脚本化消费。

> 👉 你的软件直接读取根目录下的 [`skills-index.md`](./skills-index.md)，配合查询机制即可快速获取最新的技能仓库列表。

## 如何消费索引

1. **拉取仓库或通过 Raw URL 获取**  
   ```bash
   curl -L https://raw.githubusercontent.com/hujiyo/skills-index/main/skills-index.md
   ```
2. **在工具/代理中引用**  
   使用 `scripts/skills_index.py` 提供的 `SkillsIndexClient`，可直接 `connect()` 并调用 `list_entries()`、`search_entries()` 等 API。
3. **批量同步 Awesome 列表**  
   运行 `python scripts/import_awesome.py > awesome_import.txt`，即可得到符合本仓库格式的分类/条目，便于人工审核后合并。

## 规范

### skills-index仓库目录规范

只要你的仓库的根目录包含`skills-index.md`文件，即可被解析为技能仓库索引。

```
your-skills-index-repo/
├─ skills-index.md      # 核心索引清单，唯一必需文件
└─ ...
```

### skills-index.md 规范（供需要复刻的仓库参考）

```
>start
# 注释（解析器忽略）
~分类名称
owner/repo[简介]
owner/repo/subdir
owner/repo/subdir[简介]
~另一分类
...
>end
```

- `>start` / `>end`：索引区的起止标记，一个文件仅允许一对。
- `~分类名称`：声明当前分类，直到下一次 `~` 或 `>end`。
- `owner/repo[/subdir]`：GitHub 仓库或仓库内子路径，路径分隔符固定为 `/`。
- `[简介]`（可选）：一句话描述，紧跟在仓库条目后。
- `#` 行、空行：解析器会自动忽略。

## 工具脚本一览

- `scripts/skills_index.py`：轻量解析器，提供 `connect` / `list_categories` / `search_entries` 等 API。
- `scripts/import_awesome.py`：抓取 ComposioHQ/awesome-claude-skills README，生成合规条目（自动过滤非 `owner/repo` 链接）。
- `scripts/doc.md`：脚本快速上手指南。

欢迎提交更多脚本/工具，展示如何在不同语言里消费索引。

## 贡献指南

1. Fork 仓库并创建分支：`git checkout -b feature/my-index`
2. 编辑 `skills-index.md`（请保持分类/排序的一致性）
3. 提交 PR 时附带说明：
   - 新增的技能仓库描述
   - 所属分类及推荐理由
4. 如需讨论格式扩展或 tooling，欢迎在 Issues 中交流。

## 许可证

本仓库以 Apache License 2.0 发布，仅当你 Fork / 克隆 / 修改本仓库或其脚本时需遵守该许可条款；直接请求和使用公开的 skills-index.md 数据无需任何授权。

---

让你的技能生态也讲同一种“索引语言”？欢迎加入，共建更开放的 skills-index！
