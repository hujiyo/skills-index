# Skills Index

一个极简、可机器解析的技能仓库索引格式。最初由 Paw 项目使用，如今独立成库，方便任何 AI/自动化项目引用统一的技能清单索引。

## 特点

- **格式稳定**：仅用纯文本标记（`>start` `>end` `~分类`），无需 JSON/YAML 解析器。
- **结构清晰**：按分类分组列出 `owner/repo[/path]`，适合构建 Skill Store、插件市场等资源目录。

## 规范

### skills-index仓库目录规范

只要你的仓库的根目录包含`skills-index.md`文件，即可被解析为技能仓库索引。

```
your-skills-index-repo/
├─ skills-index.md      # 核心索引清单，唯一必需文件
└─ ...
```

### skills-index.md文件规范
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

- `>start` / `>end`：索引开始与结束，二者必须成对出现，构成skills-index.md的索引区，一个skills-index.md文件中只能有一对。
- `~分类名称`：声明当前分类，直到下一次 `~` 或 `>end`；若未声明，则默认类别为“索引条目”。
- `owner/repo[/subdir]`：GitHub 仓库或仓库内子路径，路径分隔符固定为 `/`。
- `[简介]`（可选）：紧跟在仓库条目后、使用方括号包裹的一句话描述，未提供时可省略整个方括号。
- `#`：行首注释，可用于说明用途、来源或禁用某条目。

参考示例：[`skills-index.md`](./skills-index.md)

## 如何使用

1. **直接引用**  
   在项目中拉取本仓库，读取 `skills-index.md`，按上述语法解析即可获得仓库列表。
2. **作为远程索引**  
   任何支持 HTTP/GitHub Raw 的客户端，都可以通过 API（如 `https://github.com/<Anyone>/<anyname>/contents/skills-index.md`）拉取最新清单。
3. **嵌入自定义工具**  
   Paw 已实现参考 python 后端 `scripts/skills_index.py`，可用作集成示例。

如果想把 ComposioHQ/awesome-claude-skills 的 Awesome 列表批量导入到 `skills-index.md`，可以运行：

```bash
python scripts/import_awesome.py > awesome_import.txt
```

脚本会输出符合本仓库格式的分类/条目，手动拷贝即可。

欢迎提交脚本/工具，展示如何在不同语言中解析该格式。

## 贡献指南

1. Fork 仓库并创建分支：`git checkout -b feature/my-index`
2. 编辑 `skills-index.md`（请保持排序和分类一致）
3. 提交 PR 时附带变更说明：
   - 新增的技能仓库描述
   - 所属分类及推荐理由
4. 如需讨论格式扩展或 tooling，欢迎在 Issues 中发起提案。

## 许可证

本项目采用 Apache License 2.0 发布。引用或复刻时保留原始版权声明即可。

---

想让你的技能生态也讲同一种“索引语言”？欢迎加入，共建更开放的 skills-index.md！
