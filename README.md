# Skills Index

[CN](./README_CN.md)

Skills Index is a production-ready registry of Claude-compatible skills, curated from both official and community repositories. It is designed to be consumed directly by agents, IDE plug-ins, or automation pipelines through a single machine-readable file: [`skills-index.md`](./skills-index.md).

## Highlights

- **Official + community curated** – mirrors `anthropics/skills`, `hujiyo/vibe-coding`, and other active skill collections.
- **Awesome list ingestion** – automatically imports entries from `ComposioHQ/awesome-claude-skills` while keeping categorization intact.
- **Strict yet human-friendly format** – every entry follows the same `>start` / `>end` fenced block with category markers, so both humans and scripts can work with it.

> 📌 If your app knows how to read `skills-index.md`, it instantly gains a fresh, evolving catalog of Claude skills.

## How to consume the index

1. **Fetch the latest file**
   ```bash
   curl -L https://raw.githubusercontent.com/hujiyo/skills-index/main/skills-index.md
   ```
2. **Use the helper client**
   Import `SkillsIndexClient` from `scripts/skills_index.py` and call `connect()`, `list_entries()`, or `search_entries()`.
3. **Automate Awesome imports**
   Run `python scripts/import_awesome.py > awesome_import.txt` to generate ready-to-review entries from the Awesome list.

## Repository structure

```
skills-index/
├─ skills-index.md     # canonical registry (required)
├─ README.md / README_CN.md
├─ scripts/
│  ├─ skills_index.py
│  ├─ import_awesome.py
│  └─ doc.md / doc_CN.md
└─ LICENSE
```

## skills-index.md format

```
>start
# comments are ignored
~Category name
owner/repo[Optional short description]
owner/repo/subdir
owner/repo/subdir[Optional short description]
~Another category
...
>end
```

- `>start` / `>end`: delimit the single index block per file.
- `~Category name`: declares the classification for following entries until the next `~` or `>end`.
- `owner/repo[/subdir]`: GitHub repository path, optionally pointing to a subdirectory.
- `[description]`: optional inline summary placed right after the entry.
- `#` comments and blank lines: ignored by parsers.

## Tooling overview

- `scripts/skills_index.py`: lightweight parser with `connect`, `list_categories`, `list_entries`, and `search_entries` helpers.
- `scripts/import_awesome.py`: pulls the Awesome Claude Skills list and converts it into compliant entries.
- `scripts/doc.md`: quick-start and API explanations (English version) – see `doc_CN.md` for the Chinese counterpart.

## Contributing

1. Fork and branch: `git checkout -b feature/my-index`
2. Update `skills-index.md` (please keep ordering and categories consistent)
3. Open a PR with a short note describing:
   - What repositories were added or updated
   - Which categories they belong to and why
4. Feel free to discuss format extensions or tooling ideas in Issues.

## License

This repository is released under the Apache License 2.0. Cloning or forking the repo means you must follow the license; simply downloading and using the public `skills-index.md` file does not impose additional obligations.

---

Want your skill ecosystem to speak the same “index language”? Join us and build a more open Skills Index together!
