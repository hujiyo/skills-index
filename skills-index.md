# Paw Skills Index (English)

This is an example file of skills-index.md and also serves as the skill repository index file for the hujiyo/Paw project, collecting skill repositories from mainstream GitHub repositories. One skill repository address per line.

## Format Specification
- Start marker: `>start`
- End marker: `>end`
- Category marker: `~CategoryName`, all repository entries under this category will inherit this classification
- Repository entry: `username/repo-name` or `username/repo-name/custom-path`
- Optional description: `[One sentence description]` immediately following the repository entry
- Lines starting with `#` are comments and will be ignored by the parser
- Empty lines are also valid and will be ignored by the parser


# Paw Skills Index (CN)

这是skills-index.md的一个示例文件，同时也是 hujiyo/Paw 项目在 GitHub 主流仓库中收录的技能仓库索引文件。每行一个技能仓库地址。

## 格式说明
- 起始标记: `>start`
- 结束标记: `>end`
- 分类标记: `~类别名`，该类别下所有仓库条目都会继承该分类
- 仓库条目: `用户名/项目名` 或 `用户名/项目名/自定义路径`
- 可选简介: `[一句话介绍]` 紧跟在仓库条目后
- 以 `#` 开头的行是注释，会被解析器忽略
- 空行也是合法的，会被解析器忽略




>start
# 官方仓库
~Community Resources
anthropics/skills[Claude Official example skills]

# awesome-claude-skills 自动导入
~Document Processing
anthropics/skills/skills/docx[Create, edit, analyze Word docs with tracked changes, comments, formatting.]
anthropics/skills/skills/pdf[Extract text, tables, metadata, merge & annotate PDFs.]
anthropics/skills/skills/pptx[Read, generate, and adjust slides, layouts, templates.]
anthropics/skills/skills/xlsx[Spreadsheet manipulation: formulas, charts, data transformations.]
smerchek/claude-epub-skill[Converts markdown documents and chat summaries into professional EPUB ebook files.]

~Development & Code Tools
anthropics/skills/skills/web-artifacts-builder[Suite of tools for creating elaborate, multi-component claude.ai HTML artifacts using modern frontend web technologies (React, Tailwind CSS, shadcn/ui).]
zxkane/aws-skills[AWS development with CDK best practices, cost optimization MCP servers, and serverless/event-driven architecture patterns.]
ComposioHQ/awesome-claude-skills/changelog-generator[Automatically creates user-facing changelogs from git commits by analyzing history and transforming technical commits into customer-friendly release notes.]
bluzername/claude-code-terminal-title[Gives each Claud-Code terminal window a dynamic title that describes the work being done so you don't lose track of what window is doing what.]
chrisvoncsefalvay/claude-d3js-skill[Teaches Claude to produce D3 charts and interactive data visualizations.]
jthack/ffuf_claude_skill[Integrates the ffuf web fuzzer so Claude can run fuzzing tasks and analyze results for vulnerabilities.]
obra/superpowers/skills/finishing-a-development-branch[Guides completion of development work by presenting clear options and handling chosen workflow.]
conorluddy/ios-simulator-skill[Enables Claude to interact with iOS Simulator for testing and debugging iOS applications.]
sanjay3290/ai-skills/skills/jules[Delegate coding tasks to Google Jules AI agent for async bug fixes, documentation, tests, and feature implementation on GitHub repos.]
ComposioHQ/awesome-claude-skills/langsmith-fetch[Debug LangChain and LangGraph agents by automatically fetching and analyzing execution traces from LangSmith Studio. First AI observability skill for Claude Code.]
ComposioHQ/awesome-claude-skills/mcp-builder[Guides creation of high-quality MCP (Model Context Protocol) servers for integrating external APIs and services with LLMs using Python or TypeScript.]
1NickPappas/move-code-quality-skill[Analyzes Move language packages against the official Move Book Code Quality Checklist for Move 2024 Edition compliance and best practices.]
lackeyjb/playwright-skill[Model-invoked Playwright automation for testing and validating web applications.]
NeoLabHQ/context-engineering-kit/plugins/customaize-agent/skills/prompt-engineering[Teaches well-known prompt engineering techniques and patterns, including Anthropic best practices and agent persuasion principles.]
omkamal/pypict-claude-skill[Design comprehensive test cases using PICT (Pairwise Independent Combinatorial Testing) for requirements or code, generating optimized test suites with pairwise coverage.]
ykdojo/claude-code-tips/skills/reddit-fetch[Fetches Reddit content via Gemini CLI when WebFetch is blocked or returns 403 errors.]
ComposioHQ/awesome-claude-skills/skill-creator[Provides guidance for creating effective Claude Skills that extend capabilities with specialized knowledge, workflows, and tool integrations.]
yusufkaraaslan/Skill_Seekers[Automatically converts any documentation website into a Claude AI skill in minutes.]
NeoLabHQ/context-engineering-kit/plugins/ddd/skills/software-architecture[Implements design patterns including Clean Architecture, SOLID principles, and comprehensive software design best practices.]
NeoLabHQ/context-engineering-kit/plugins/sadd/skills/subagent-driven-development[Dispatches independent subagents for individual tasks with code review checkpoints between iterations for rapid, controlled development.]
obra/superpowers/skills/test-driven-development[Use when implementing any feature or bugfix, before writing implementation code.]
obra/superpowers/skills/using-git-worktrees[Creates isolated git worktrees with smart directory selection and safety verification.]
ComposioHQ/awesome-claude-skills/connect[Connect Claude to any app. Send emails, create issues, post messages, update databases - take real actions across Gmail, Slack, GitHub, Notion, and 1000+ services.]
ComposioHQ/awesome-claude-skills/webapp-testing[Tests local web applications using Playwright for verifying frontend functionality, debugging UI behavior, and capturing screenshots.]

~Data & Analysis
coffeefuelbump/csv-data-summarizer-claude-skill[Automatically analyzes CSV files and generates comprehensive insights with visualizations without requiring user prompts.]
sanjay3290/ai-skills/skills/deep-research[Execute autonomous multi-step research using Gemini Deep Research Agent for market analysis, competitive landscaping, and literature reviews.]
sanjay3290/ai-skills/skills/postgres[Execute safe read-only SQL queries against PostgreSQL databases with multi-connection support and defense-in-depth security.]
obra/superpowers/skills/root-cause-tracing[Use when errors occur deep in execution and you need to trace back to find the original trigger.]

~Business & Marketing
ComposioHQ/awesome-claude-skills/brand-guidelines[Applies Anthropic's official brand colors and typography to artifacts for consistent visual identity and professional design standards.]
ComposioHQ/awesome-claude-skills/competitive-ads-extractor[Extracts and analyzes competitors' ads from ad libraries to understand messaging and creative approaches that resonate.]
ComposioHQ/awesome-claude-skills/domain-name-brainstormer[Generates creative domain name ideas and checks availability across multiple TLDs including .com, .io, .dev, and .ai extensions.]
ComposioHQ/awesome-claude-skills/internal-comms[Helps write internal communications including 3P updates, company newsletters, FAQs, status reports, and project updates using company-specific formats.]
ComposioHQ/awesome-claude-skills/lead-research-assistant[Identifies and qualifies high-quality leads by analyzing your product, searching for target companies, and providing actionable outreach strategies.]

~Communication & Writing
michalparkola/tapestry-skills-for-claude-code/article-extractor[Extract full article text and metadata from web pages.]
obra/superpowers/skills/brainstorming[Transform rough ideas into fully-formed designs through structured questioning and alternative exploration.]
ComposioHQ/awesome-claude-skills/content-research-writer[Assists in writing high-quality content by conducting research, adding citations, improving hooks, and providing section-by-section feedback.]
emaynard/claude-family-history-research-skill[Provides assistance with planning family history and genealogy research projects.]
ComposioHQ/awesome-claude-skills/meeting-insights-analyzer[Analyzes meeting transcripts to uncover behavioral patterns including conflict avoidance, speaking ratios, filler words, and leadership style.]
PleasePrompto/notebooklm-skill[Lets Claude Code chat directly with NotebookLM for source-grounded answers based exclusively on uploaded documents.]
ComposioHQ/awesome-claude-skills/twitter-algorithm-optimizer[Analyze and optimize tweets for maximum reach using Twitter's open-source algorithm insights. Rewrite and edit tweets to improve engagement and visibility.]

~Creative & Media
ComposioHQ/awesome-claude-skills/canvas-design[Creates beautiful visual art in PNG and PDF documents using design philosophy and aesthetic principles for posters, designs, and static pieces.]
sanjay3290/ai-skills/skills/imagen[Generate images using Google Gemini's image generation API for UI mockups, icons, illustrations, and visual assets.]
ComposioHQ/awesome-claude-skills/image-enhancer[Improves image and screenshot quality by enhancing resolution, sharpness, and clarity for professional presentations and documentation.]
ComposioHQ/awesome-claude-skills/slack-gif-creator[Creates animated GIFs optimized for Slack with validators for size constraints and composable animation primitives.]
ComposioHQ/awesome-claude-skills/theme-factory[Applies professional font and color themes to artifacts including slides, docs, reports, and HTML landing pages with 10 pre-set themes.]
ComposioHQ/awesome-claude-skills/video-downloader[Downloads videos from YouTube and other platforms for offline viewing, editing, or archival with support for various formats and quality options.]
michalparkola/tapestry-skills-for-claude-code/youtube-transcript[Fetch transcripts from YouTube videos and prepare summaries.]

~Productivity & Organization
ComposioHQ/awesome-claude-skills/file-organizer[Intelligently organizes files and folders by understanding context, finding duplicates, and suggesting better organizational structures.]
ComposioHQ/awesome-claude-skills/invoice-organizer[Automatically organizes invoices and receipts for tax preparation by reading files, extracting information, and renaming consistently.]
NeoLabHQ/context-engineering-kit/plugins/kaizen/skills/kaizen[Applies continuous improvement methodology with multiple analytical approaches, based on Japanese Kaizen philosophy and Lean methodology.]
haunchen/n8n-skills[Enables AI assistants to directly understand and operate n8n workflows.]
ComposioHQ/awesome-claude-skills/raffle-winner-picker[Randomly selects winners from lists, spreadsheets, or Google Sheets for giveaways and contests with cryptographically secure randomness.]
ComposioHQ/awesome-claude-skills/tailored-resume-generator[Analyzes job descriptions and generates tailored resumes that highlight relevant experience, skills, and achievements to maximize interview chances.]
michalparkola/tapestry-skills-for-claude-code/ship-learn-next[Skill to help iterate on what to build or learn next, based on feedback loops.]
michalparkola/tapestry-skills-for-claude-code/tapestry[Interlink and summarize related documents into knowledge networks.]

~Collaboration & Project Management
mhattingpete/claude-skills-marketplace/engineering-workflow-plugin/skills/git-pushing[Automate git operations and repository interactions.]
sanjay3290/ai-skills/skills[Suite of Google Workspace integrations: Gmail, Calendar, Chat, Docs, Sheets, Slides, and Drive with cross-platform OAuth.]
sanjay3290/ai-skills/skills/outline[Search, read, create, and manage documents in Outline wiki instances (cloud or self-hosted).]
mhattingpete/claude-skills-marketplace/engineering-workflow-plugin/skills/review-implementing[Evaluate code implementation plans and align with specs.]
mhattingpete/claude-skills-marketplace/engineering-workflow-plugin/skills/test-fixing[Detect failing tests and propose patches or fixes.]

~Security & Systems
mhattingpete/claude-skills-marketplace/computer-forensics-skills/skills/computer-forensics[Digital forensics analysis and investigation techniques.]
mhattingpete/claude-skills-marketplace/computer-forensics-skills/skills/file-deletion[Secure file deletion and data sanitization methods.]
mhattingpete/claude-skills-marketplace/computer-forensics-skills/skills/metadata-extraction[Extract and analyze file metadata for forensic purposes.]
jthack/threat-hunting-with-sigma-rules-skill[Use Sigma detection rules to hunt for threats and analyze security events.]

# 个人技能仓库
~other
hujiyo/vibe-coding-awareness[a skill brief for AI agents or developers inheriting multi-agent / AI-generated codebases]
hujiyo/chinese-policy-analysis[chinese policy analysis skill for agents]

>end
