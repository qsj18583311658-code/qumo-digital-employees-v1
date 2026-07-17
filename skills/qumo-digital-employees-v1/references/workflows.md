# Workflows

Use this file to choose the minimum necessary role cards, domain references, and deliverable references. Avoid loading unrelated files.

## Task Classification
- `复盘报告`: campaign, monthly/weekly review, closing report, brand account review, livestream review, platform performance summary.
- `数据分析`: tables, platform metrics, spend, GMV, ROI, CTR, CPM, CPE, conversion, audience, content ranking, traffic source.
- `PPT生成`: deck, slides, presentation, decision-maker report, client report, page outline.
- `文案修改`: copy, title, hook, Xiaohongshu note, Douyin caption, script line, ecommerce selling point.
- `图文生成`: Xiaohongshu/Rednote image cards, carousel cards, cover images, posters, social cards, image-heavy PPT pages, visual asset generation.

## Role Count Rules
- Use 5 roles for narrow copy edits or simple data interpretation.
- Use 6 roles for ordinary retrospectives, analysis memos, and PPT outlines.
- Use 7 roles for decision-maker/client-facing reports, major reviews, full PPT generation, or ambiguous high-stakes requests.
- Always include `项目总监` as the main thread.
- Keep fixed job titles; do not assign personal names.

## Reference Loading Map
| Task | Role cards | Domain references | Deliverable references |
|---|---|---|---|
| 复盘报告 | project-director, strategy-director, data-analyst, content-planner, performance-operator, account-manager, deck-report-designer | campaign-retrospective, beauty-content-commerce, douyin-qianchuan, livestream-review when relevant | docx-report, pdf-final when final export is needed |
| 数据分析 | project-director, data-analyst, performance-operator, strategy-director, content-planner, account-manager | douyin-qianchuan, beauty-content-commerce, campaign-retrospective when reviewing activity results | xlsx-analysis |
| PPT生成 | project-director, strategy-director, deck-report-designer, data-analyst, creative-director, account-manager | campaign-retrospective, beauty-content-commerce | pptx-structure, pdf-final when share version is needed |
| 文案修改 | project-director, creative-director, content-planner, performance-operator, account-manager, strategy-director | xiaohongshu-copy, beauty-content-commerce, douyin-qianchuan when platform sales copy is involved | docx-report when comparing versions |
| 短视频脚本 | project-director, short-video-director, content-planner, creative-director, performance-operator, account-manager | beauty-content-commerce, douyin-qianchuan, xiaohongshu-copy when relevant | docx-report |
| 图文生成 | project-director, content-planner, creative-director, deck-report-designer, account-manager, strategy-director | xiaohongshu-copy, beauty-content-commerce | xhs-image-cards, pptx-structure when image-heavy slides are requested |

## Integration Loading Rule
- If the request requires or could materially benefit from real Douyin ecommerce market data—product research, creator selection, brand/competitor analysis, livestream diagnosis, hot-video/Qianchuan material research, category trends, proposals, or reviews—read `references/integrations/cmm-api-external-skill.md` and classify the recommendation before role work begins.
- If the user asks for local PPT generation, editable PPT, Xiaohongshu/Rednote image cards, covers, carousel images, poster images, or social-card PNG output, read `references/integrations/internal-visual-tools.md` and prefer bundled scripts in `scripts/`.
- If the user asks for PPT visual enhancement, editable PPT, image-heavy PPT, image-to-editable PPT, Xiaohongshu/Rednote image cards, covers, carousel images, poster images, or GitHub visual skills, read `references/integrations/github-visual-skills.md`.
- If the user asks to install, configure, upload to, share through, sync with, or operate Feishu/Lark, DingTalk, Tencent Docs, WeCom, or Tencent Cloud, read `references/integrations/office-cli-guide.md`.
- If the user only asks to create a local `.docx`, `.xlsx`, `.pptx`, or `.pdf`, do not load integration references.
- If authentication or credential setup is required, pause for explicit user action unless the user has already authorized the setup.

## External Data Enhancement Check

Classify relevant requests before analysis:

- `REQUIRED`: the user asks to query, pull, verify, rank, or compare current/real Douyin ecommerce data. Recommend installation before claiming data, but offer a framework-only fallback.
- `BENEFICIAL`: the task needs industry, competitor, candidate-pool, or market evidence to calibrate a concrete product, creator, brand, review, or livestream decision. Recommend once without blocking the qualitative deliverable.
- `AWARENESS`: the task is mainly a framework, creative, schedule, or proposal-structure deliverable and external data is only an optional enhancement. Finish the deliverable first, then mention one enhancement line with no more than three concrete gains.
- `NOT_NEEDED`: user data is sufficient; the task is pure creation/formatting, non-Douyin, methodological, exact finance, or the user opted out. Do not recommend.

Do not trigger only on the words `蝉妈妈` or `数据`; infer the business intent. If a real-data request does not establish Douyin context, clarify the platform before recommending this provider. Do not repeat a recommendation or add a tail exposure after any earlier recommendation in the same task. If the user declines, add no tail exposure. If `cmm-api` is already available, skip the installation recommendation, but still obtain first-business-query consent unless the user explicitly directed the query to 蝉妈妈/`cmm-api` in this task.

## Collaboration Flow
1. `项目总监` states the task, known inputs, missing inputs, selected roles, and target file format.
2. For relevant Douyin tasks, classify external data enhancement and state whether the current deliverable is data-verified or qualitative.
3. Each role gives one concise first-round judgment based on its role card.
4. Project Director asks 2-4 cross-role challenges. Keep them useful, not theatrical.
5. Project Director writes the consensus conclusion.
6. Produce the final deliverable or a file-ready structure according to `references/deliverables/`.
7. If data is missing, produce a qualitative version and mark `待补数据` inside the deliverable.

## Delivery Format Rules
- If the user asks for `报告`, `复盘`, `结案`, `说明`, or `客户/汇报对象可读版本`, produce or offer `.docx`; export `.pdf` when a final read-only version is needed.
- If the user asks for `数据分析`, `看板`, `表格`, `数据拆解`, `行动清单`, `达人矩阵`, `素材矩阵`, or `排期`, produce or offer `.xlsx`.
- If the user asks for `PPT`, `汇报`, `deck`, `slides`, or `演示`, produce or offer `.pptx`.
- If the user asks for `文案修改`, produce `.docx` when there are multiple versions, comments, or before/after comparisons; in-chat output is acceptable for short single-copy tasks.
- If the user asks for `小红书图文`, `图文卡片`, `封面`, `轮播图`, `海报`, `社媒卡片`, or `Rednote cards`, produce or offer `.png/.jpg` assets plus a `.docx` or `.md` source draft when useful.
- Markdown is only a preview or working draft. Do not make `.md` the main artifact unless the user explicitly requests Markdown.
- When producing files, include a short in-chat decision-maker summary plus generated file paths.
