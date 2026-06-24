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
anthropics/skills[Claude Official example skills | Claude 官方示例技能]

# awesome-claude-skills 自动导入
~Document Processing
anthropics/skills/skills/docx[Create, edit, analyze Word docs with tracked changes, comments, formatting. | 创建、编辑、分析 Word 文档，支持修订追踪、评论和格式设置]
anthropics/skills/skills/pdf[Extract text, tables, metadata, merge & annotate PDFs. | 提取 PDF 文本、表格、元数据，合并和批注 PDF]
anthropics/skills/skills/pptx[Read, generate, and adjust slides, layouts, templates. | 读取、生成和调整幻灯片、布局和模板]
anthropics/skills/skills/xlsx[Spreadsheet manipulation: formulas, charts, data transformations. | 电子表格操作：公式、图表、数据转换]
smerchek/claude-epub-skill[Converts markdown documents and chat summaries into professional EPUB ebook files. | 将 Markdown 文档和聊天记录转换为专业的 EPUB 电子书]

~Development & Code Tools
anthropics/skills/skills/web-artifacts-builder[Suite of tools for creating elaborate, multi-component claude.ai HTML artifacts using modern frontend web technologies (React, Tailwind CSS, shadcn/ui). | 使用现代前端技术（React、Tailwind CSS、shadcn/ui）创建复杂多组件 HTML 工件的工具套件]
zxkane/aws-skills[AWS development with CDK best practices, cost optimization MCP servers, and serverless/event-driven architecture patterns. | AWS 开发最佳实践，包含 CDK、成本优化的 MCP 服务器和无服务器/事件驱动架构模式]
ComposioHQ/awesome-claude-skills/changelog-generator[Automatically creates user-facing changelogs from git commits by analyzing history and transforming technical commits into customer-friendly release notes. | 自动从 Git 提交历史生成面向用户的更新日志，将技术提交转换为客户友好的发布说明]
bluzername/claude-code-terminal-title[Gives each Claud-Code terminal window a dynamic title that describes the work being done so you don't lose track of what window is doing what. | 为每个 Claude Code 终端窗口设置动态标题，描述正在进行的工作，避免混淆]
chrisvoncsefalvay/claude-d3js-skill[Teaches Claude to produce D3 charts and interactive data visualizations. | 教授 Claude 生成 D3 图表和交互式数据可视化]
jthack/ffuf_claude_skill[Integrates the ffuf web fuzzer so Claude can run fuzzing tasks and analyze results for vulnerabilities. | 集成 ffuf Web 模糊测试器，让 Claude 执行模糊测试任务并分析漏洞]
obra/superpowers/skills/finishing-a-development-branch[Guides completion of development work by presenting clear options and handling chosen workflow. | 指导完成开发工作，提供清晰的选项并处理选定的工作流程]
conorluddy/ios-simulator-skill[Enables Claude to interact with iOS Simulator for testing and debugging iOS applications. | 让 Claude 能够与 iOS 模拟器交互，用于测试和调试 iOS 应用]
sanjay3290/ai-skills/skills/jules[Delegate coding tasks to Google Jules AI agent for async bug fixes, documentation, tests, and feature implementation on GitHub repos. | 将编码任务委派给 Google Jules AI 代理，异步修复 Bug、编写文档、测试和在 GitHub 仓库实现功能]
ComposioHQ/awesome-claude-skills/langsmith-fetch[Debug LangChain and LangGraph agents by automatically fetching and analyzing execution traces from LangSmith Studio. First AI observability skill for Claude Code. | 通过自动获取和分析 LangSmith Studio 的执行跟踪来调试 LangChain 和 LangGraph 代理。Claude Code 的首个 AI 可观测性技能]
ComposioHQ/awesome-claude-skills/mcp-builder[Guides creation of high-quality MCP (Model Context Protocol) servers for integrating external APIs and services with LLMs using Python or TypeScript. | 指导创建高质量 MCP（模型上下文协议）服务器，使用 Python 或 TypeScript 将外部 API 和服务与 LLM 集成]
1NickPappas/move-code-quality-skill[Analyzes Move language packages against the official Move Book Code Quality Checklist for Move 2024 Edition compliance and best practices. | 根据官方 Move Book 代码质量检查表分析 Move 语言包，确保符合 Move 2024 版规范和最佳实践]
lackeyjb/playwright-skill[Model-invoked Playwright automation for testing and validating web applications. | 模型调用的 Playwright 自动化测试和验证 Web 应用]
NeoLabHQ/context-engineering-kit/plugins/customaize-agent/skills/prompt-engineering[Teaches well-known prompt engineering techniques and patterns, including Anthropic best practices and agent persuasion principles. | 教授著名的提示工程技术和模式，包括 Anthropic 最佳实践和代理说服原则]
omkamal/pypict-claude-skill[Design comprehensive test cases using PICT (Pairwise Independent Combinatorial Testing) for requirements or code, generating optimized test suites with pairwise coverage. | 使用 PICT（成对独立组合测试）为需求或代码设计全面的测试用例，生成具有成对覆盖的优化测试套件]
ykdojo/claude-code-tips/skills/reddit-fetch[Fetches Reddit content via Gemini CLI when WebFetch is blocked or returns 403 errors. | 当 WebFetch 被阻止或返回 403 错误时，通过 Gemini CLI 获取 Reddit 内容]
ComposioHQ/awesome-claude-skills/skill-creator[Provides guidance for creating effective Claude Skills that extend capabilities with specialized knowledge, workflows, and tool integrations. | 提供创建有效 Claude 技能的指导，通过专业知识、工作流程和工具集成扩展能力]
yusufkaraaslan/Skill_Seekers[Automatically converts any documentation website into a Claude AI skill in minutes. | 在几分钟内自动将任何文档网站转换为 Claude AI 技能]
NeoLabHQ/context-engineering-kit/plugins/ddd/skills/software-architecture[Implements design patterns including Clean Architecture, SOLID principles, and comprehensive software design best practices. | 实现设计模式，包括整洁架构、SOLID 原则和全面的软件设计最佳实践]
NeoLabHQ/context-engineering-kit/plugins/sadd/skills/subagent-driven-development[Dispatches independent subagents for individual tasks with code review checkpoints between iterations for rapid, controlled development. | 为单个任务调度独立的子代理，在迭代之间进行代码审查检查点，实现快速、受控的开发]
obra/superpowers/skills/test-driven-development[Use when implementing any feature or bugfix, before writing implementation code. | 在编写实现代码之前，用于实现任何功能或修复 Bug]
obra/superpowers/skills/using-git-worktrees[Creates isolated git worktrees with smart directory selection and safety verification. | 创建隔离的 Git 工作树，具有智能目录选择和安全验证]
ComposioHQ/awesome-claude-skills/connect[Connect Claude to any app. Send emails, create issues, post messages, update databases - take real actions across Gmail, Slack, GitHub, Notion, and 1000+ services. | 将 Claude 连接到任何应用。发送邮件、创建问题、发布消息、更新数据库 - 在 Gmail、Slack、GitHub、Notion 和 1000+ 服务中执行真实操作]
ComposioHQ/awesome-claude-skills/webapp-testing[Tests local web applications using Playwright for verifying frontend functionality, debugging UI behavior, and capturing screenshots. | 使用 Playwright 测试本地 Web 应用，验证前端功能、调试 UI 行为和捕获截图]

~Data & Analysis
anthropics/knowledge-work-plugins/data/skills/data-context-extractor[Extract and understand data context for better analysis. | 提取和理解数据上下文以进行更好的分析]
anthropics/knowledge-work-plugins/data/skills/data-exploration[Explore datasets to uncover insights and patterns. | 探索数据集以发现洞察和模式]
anthropics/knowledge-work-plugins/data/skills/data-validation[Validate data quality and integrity before analysis. | 在分析前验证数据质量和完整性]
anthropics/knowledge-work-plugins/data/skills/data-visualization[Create charts, graphs, and visual representations of data. | 创建图表和数据的视觉表示]
anthropics/knowledge-work-plugins/data/skills/interactive-dashboard-builder[Build interactive dashboards for data monitoring. | 构建用于数据监控的交互式仪表板]
anthropics/knowledge-work-plugins/data/skills/sql-queries[Write and execute SQL queries for data retrieval. | 编写和执行 SQL 查询以检索数据]
anthropics/knowledge-work-plugins/data/skills/statistical-analysis[Perform statistical analysis on datasets. | 对数据集执行统计分析]
coffeefuelbump/csv-data-summarizer-claude-skill[Automatically analyzes CSV files and generates comprehensive insights with visualizations without requiring user prompts. | 自动分析 CSV 文件并生成全面的可视化洞察，无需用户提示]
sanjay3290/ai-skills/skills/deep-research[Execute autonomous multi-step research using Gemini Deep Research Agent for market analysis, competitive landscaping, and literature reviews. | 使用 Gemini Deep Research 代理执行自主多步研究，进行市场分析、竞争格局研究和文献综述]
sanjay3290/ai-skills/skills/postgres[Execute safe read-only SQL queries against PostgreSQL databases with multi-connection support and defense-in-depth security. | 对 PostgreSQL 数据库执行安全的只读 SQL 查询，支持多连接和纵深防御安全]
obra/superpowers/skills/root-cause-tracing[Use when errors occur deep in execution and you need to trace back to find the original trigger. | 当执行过程中出现深层错误需要追溯以找到原始触发器时使用]

~Sales & Customer Support
anthropics/knowledge-work-plugins/sales/skills/account-research[Research prospects and accounts for sales preparation. | 研究潜在客户和账户以进行销售准备]
anthropics/knowledge-work-plugins/sales/skills/call-prep[Prepare for sales calls with relevant context. | 使用相关上下文准备销售电话]
anthropics/knowledge-work-plugins/sales/skills/competitive-intelligence[Gather and analyze competitive intelligence. | 收集和分析竞争情报]
anthropics/knowledge-work-plugins/sales/skills/create-an-asset[Create sales assets and collateral. | 创建销售资产和附属材料]
anthropics/knowledge-work-plugins/sales/skills/daily-briefing[Daily sales briefing and pipeline review. | 每日销售简报和管道审查]
anthropics/knowledge-work-plugins/sales/skills/draft-outreach[Draft outreach emails and messages. | 起草外联邮件和消息]
anthropics/knowledge-work-plugins/customer-support/skills/customer-research[Research customer context and history. | 研究客户背景和历史]
anthropics/knowledge-work-plugins/customer-support/skills/escalation[Handle ticket escalations effectively. | 有效处理工单升级]
anthropics/knowledge-work-plugins/customer-support/skills/knowledge-management[Manage knowledge base articles. | 管理知识库文章]
anthropics/knowledge-work-plugins/customer-support/skills/response-drafting[Draft customer support responses. | 起草客户支持回复]
anthropics/knowledge-work-plugins/customer-support/skills/ticket-triage[Triage and prioritize support tickets. | 分类和优先处理支持工单]
ComposioHQ/awesome-claude-skills/lead-research-assistant[Identifies and qualifies high-quality leads by analyzing your product, searching for target companies, and providing actionable outreach strategies. | 通过分析您的产品、搜索目标公司并提供可操作的外联策略来识别和评估高质量潜在客户]

~Communication & Writing
michalparkola/tapestry-skills-for-claude-code/article-extractor[Extract full article text and metadata from web pages. | 从网页提取完整文章文本和元数据]
obra/superpowers/skills/brainstorming[Transform rough ideas into fully-formed designs through structured questioning and alternative exploration. | 通过结构化提问和替代探索将粗略的想法转化为完整的设计]
ComposioHQ/awesome-claude-skills/content-research-writer[Assists in writing high-quality content by conducting research, adding citations, improving hooks, and providing section-by-section feedback. | 通过进行研究、添加引用、改进开头和提供逐段反馈来协助撰写高质量内容]
emaynard/claude-family-history-research-skill[Provides assistance with planning family history and genealogy research projects. | 为家族史和家谱研究项目的规划提供帮助]
ComposioHQ/awesome-claude-skills/meeting-insights-analyzer[Analyzes meeting transcripts to uncover behavioral patterns including conflict avoidance, speaking ratios, filler words, and leadership style. | 分析会议记录以发现行为模式，包括冲突回避、发言比例、填充词和领导风格]
PleasePrompto/notebooklm-skill[Lets Claude Code chat directly with NotebookLM for source-grounded answers based exclusively on uploaded documents. | 让 Claude Code 直接与 NotebookLM 对话，获取基于上传文档的答案]
ComposioHQ/awesome-claude-skills/twitter-algorithm-optimizer[Analyze and optimize tweets for maximum reach using Twitter's open-source algorithm insights. Rewrite and edit tweets to improve engagement and visibility. | 使用 Twitter 开源算法洞察分析和优化推文以获得最大覆盖范围。重写和编辑推文以提高参与度和可见性]
Xquik-dev/hermes-tweet/skills/hermes-tweet[Hermes Agent X/Twitter workflow skill for read-first social listening, account context, monitoring, and approval-gated actions through Xquik. | Hermes Agent X/Twitter 工作流技能，通过 Xquik 支持读优先社交监听、账户上下文、监控和审批门控动作]

~Creative & Media
ComposioHQ/awesome-claude-skills/canvas-design[Creates beautiful visual art in PNG and PDF documents using design philosophy and aesthetic principles for posters, designs, and static pieces. | 使用设计哲学和美学原则在 PNG 和 PDF 文档中创建精美的视觉艺术，包括海报、设计和静态作品]
sanjay3290/ai-skills/skills/imagen[Generate images using Google Gemini's image generation API for UI mockups, icons, illustrations, and visual assets. | 使用 Google Gemini 图像生成 API 生成 UI 模型、图标、插图和视觉资产]
ComposioHQ/awesome-claude-skills/image-enhancer[Improves image and screenshot quality by enhancing resolution, sharpness, and clarity for professional presentations and documentation. | 通过提高分辨率、清晰度和锐利度来改善图像和截图质量，用于专业演示和文档]
ComposioHQ/awesome-claude-skills/slack-gif-creator[Creates animated GIFs optimized for Slack with validators for size constraints and composable animation primitives. | 创建针对 Slack 优化的动画 GIF，具有大小限制验证器和可组合的动画原语]
ComposioHQ/awesome-claude-skills/theme-factory[Applies professional font and color themes to artifacts including slides, docs, reports, and HTML landing pages with 10 pre-set themes. | 将专业字体和颜色主题应用于工件，包括幻灯片、文档、报告和 HTML 登陆页面，提供 10 种预设主题]
ComposioHQ/awesome-claude-skills/video-downloader[Downloads videos from YouTube and other platforms for offline viewing, editing, or archival with support for various formats and quality options. | 从 YouTube 和其他平台下载视频以进行离线观看、编辑或存档，支持各种格式和质量选项]
michalparkola/tapestry-skills-for-claude-code/youtube-transcript[Fetch transcripts from YouTube videos and prepare summaries. | 获取 YouTube 视频的字幕并准备摘要]

~Productivity & Organization
anthropics/knowledge-work-plugins/productivity/skills/memory-management[Manage personal context and memory for more personalized assistance. | 管理个人上下文和记忆以提供更个性化的帮助]
anthropics/knowledge-work-plugins/productivity/skills/task-management[Manage tasks, calendars, and daily workflows. | 管理任务、日历和日常工作流程]
ComposioHQ/awesome-claude-skills/file-organizer[Intelligently organizes files and folders by understanding context, finding duplicates, and suggesting better organizational structures. | 通过理解上下文、查找重复项并建议更好的组织结构来智能组织文件和文件夹]
ComposioHQ/awesome-claude-skills/invoice-organizer[Automatically organizes invoices and receipts for tax preparation by reading files, extracting information, and renaming consistently. | 通过读取文件、提取信息并一致地重命名，自动为税务准备组织发票和收据]
NeoLabHQ/context-engineering-kit/plugins/kaizen/skills/kaizen[Applies continuous improvement methodology with multiple analytical approaches, based on Japanese Kaizen philosophy and Lean methodology. | 基于日本 Kaizen 哲学和精益方法论，应用持续改进方法和多种分析方法]
haunchen/n8n-skills[Enables AI assistants to directly understand and operate n8n workflows. | 使 AI 助手能够直接理解和操作 n8n 工作流]
ComposioHQ/awesome-claude-skills/raffle-winner-picker[Randomly selects winners from lists, spreadsheets, or Google Sheets for giveaways and contests with cryptographically secure randomness. | 从列表、电子表格或 Google 表格中随机选择获胜者，用于赠品和竞赛，具有加密安全的随机性]
ComposioHQ/awesome-claude-skills/tailored-resume-generator[Analyzes job descriptions and generates tailored resumes that highlight relevant experience, skills, and achievements to maximize interview chances. | 分析职位描述并生成定制简历，突出相关经验、技能和成就，以最大化面试机会]
michalparkola/tapestry-skills-for-claude-code/ship-learn-next[Skill to help iterate on what to build or learn next, based on feedback loops. | 帮助基于反馈循环迭代下一个要构建或学习的内容的技能]
michalparkola/tapestry-skills-for-claude-code/tapestry[Interlink and summarize related documents into knowledge networks. | 将相关文档互连并总结为知识网络]

~Collaboration & Project Management
anthropics/knowledge-work-plugins/product-management/skills/competitive-analysis[Track and analyze competitive landscape. | 跟踪和分析竞争格局]
anthropics/knowledge-work-plugins/product-management/skills/feature-spec[Write feature specifications and requirements. | 编写功能规格和需求]
anthropics/knowledge-work-plugins/product-management/skills/metrics-tracking[Track product metrics and KPIs. | 跟踪产品指标和 KPI]
anthropics/knowledge-work-plugins/product-management/skills/roadmap-management[Plan and manage product roadmaps. | 规划和管理产品路线图]
anthropics/knowledge-work-plugins/product-management/skills/stakeholder-comms[Communicate with stakeholders and keep them updated. | 与利益相关者沟通并保持他们了解最新情况]
anthropics/knowledge-work-plugins/product-management/skills/user-research-synthesis[Synthesize user research findings. | 综合用户研究发现]
mhattingpete/claude-skills-marketplace/engineering-workflow-plugin/skills/git-pushing[Automate git operations and repository interactions. | 自动化 Git 操作和仓库交互]
sanjay3290/ai-skills/skills[Suite of Google Workspace integrations: Gmail, Calendar, Chat, Docs, Sheets, Slides, and Drive with cross-platform OAuth. | Google Workspace 集成套件：Gmail、日历、聊天、文档、表格、幻灯片和云端硬盘，支持跨平台 OAuth]
sanjay3290/ai-skills/skills/outline[Search, read, create, and manage documents in Outline wiki instances (cloud or self-hosted). | 在 Outline wiki 实例（云端或自托管）中搜索、阅读、创建和管理文档]
mhattingpete/claude-skills-marketplace/engineering-workflow-plugin/skills/review-implementing[Evaluate code implementation plans and align with specs. | 评估代码实现计划并与规范对齐]
mhattingpete/claude-skills-marketplace/engineering-workflow-plugin/skills/test-fixing[Detect failing tests and propose patches or fixes. | 检测失败的测试并提出补丁或修复]

~Security & Systems
anthropics/knowledge-work-plugins/enterprise-search/skills/knowledge-synthesis[Synthesize information from enterprise search results. | 综合企业搜索结果中的信息]
anthropics/knowledge-work-plugins/enterprise-search/skills/search-strategy[Develop effective enterprise search strategies. | 开发有效的企业搜索策略]
anthropics/knowledge-work-plugins/enterprise-search/skills/source-management[Manage and configure enterprise search sources. | 管理和配置企业搜索源]
mhattingpete/claude-skills-marketplace/computer-forensics-skills/skills/computer-forensics[Digital forensics analysis and investigation techniques. | 数字取证分析和调查技术]
mhattingpete/claude-skills-marketplace/computer-forensics-skills/skills/file-deletion[Secure file deletion and data sanitization methods. | 安全文件删除和数据清理方法]
mhattingpete/claude-skills-marketplace/computer-forensics-skills/skills/metadata-extraction[Extract and analyze file metadata for forensic purposes. | 提取和分析用于取证目的的文件元数据]
jthack/threat-hunting-with-sigma-rules-skill[Use Sigma detection rules to hunt for threats and analyze security events. | 使用 Sigma 检测规则来搜索威胁和分析安全事件]

# 其他分类
~Legal & Finance
anthropics/knowledge-work-plugins/legal/skills/canned-responses[Use templated legal responses for common scenarios. | 对常见场景使用模板化的法律回复]
anthropics/knowledge-work-plugins/legal/skills/compliance[Navigate compliance requirements and regulations. | 了解合规要求和法规]
anthropics/knowledge-work-plugins/legal/skills/contract-review[Review contracts and identify key terms and risks. | 审查合同并识别关键条款和风险]
anthropics/knowledge-work-plugins/legal/skills/legal-risk-assessment[Assess legal risks in documents and situations. | 评估文件和情况中的法律风险]
anthropics/knowledge-work-plugins/legal/skills/meeting-briefing[Prepare for legal meetings and discussions. | 为法律会议和讨论做准备]
anthropics/knowledge-work-plugins/legal/skills/nda-triage[Triage and review NDAs efficiently. | 高效分类和审查保密协议]
anthropics/knowledge-work-plugins/finance/skills/audit-support[Support audit processes and documentation. | 支持审计流程和文档]
anthropics/knowledge-work-plugins/finance/skills/close-management[Manage month-end and year-end close processes. | 管理月末和年末结账流程]
anthropics/knowledge-work-plugins/finance/skills/financial-statements[Generate and analyze financial statements. | 生成和分析财务报表]
anthropics/knowledge-work-plugins/finance/skills/journal-entry-prep[Prepare journal entries for accounting. | 为会计准备日记账分录]
anthropics/knowledge-work-plugins/finance/skills/reconciliation[Reconcile accounts and transactions. | 对账和交易调节]
anthropics/knowledge-work-plugins/finance/skills/variance-analysis[Analyze financial variances and differences. | 分析财务差异和变化]

~Bio Research & Scientific
anthropics/knowledge-work-plugins/bio-research/skills/instrument-data-to-allotrope[Convert instrument data to Allotrope format. | 将仪器数据转换为 Allotrope 格式]
anthropics/knowledge-work-plugins/bio-research/skills/nextflow-development[Develop Nextflow workflows for bioinformatics. | 为生物信息学开发 Nextflow 工作流]
anthropics/knowledge-work-plugins/bio-research/skills/scientific-problem-selection[Select and prioritize scientific research problems. | 选择和优先考虑科学研究问题]
anthropics/knowledge-work-plugins/bio-research/skills/scvi-tools[Use scvi-tools for single-cell analysis. | 使用 scvi-tools 进行单细胞分析]
anthropics/knowledge-work-plugins/bio-research/skills/single-cell-rna-qc[Perform quality control on single-cell RNA data. | 对单细胞 RNA 数据进行质量控制]

~Plugin Development
anthropics/knowledge-work-plugins/cowork-plugin-management/skills/cowork-plugin-customizer[Create and customize Cowork plugins for specific workflows. | 为特定工作流创建和定制 Cowork 插件]
~other
hujiyo/vibe-coding-awareness[a skill brief for AI agents or developers inheriting multi-agent / AI-generated codebases | 面向 AI 代理或继承多代理/AI 生成代码库的开发者技能简介]
hujiyo/chinese-policy-analysis[chinese policy analysis skill for agents | 面向代理的中文政策分析技能]

>end
