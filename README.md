# Claude Code skills

Copied into `.claude/skills/` so Claude Code loads them automatically in this project.

| Skill | Source |
|---|---|
| design-taste-frontend | github.com/Leonxlnx/taste-skill |
| web-design-guidelines | github.com/vercel-labs/agent-skills |
| image-to-code | github.com/Leonxlnx/imagegen-skills |
| playwright-cli | github.com/microsoft/playwright-cli (needs `npm i -g @playwright/cli`) |
| marketing skills (53: copywriting, cro, ads, emails, seo-audit, pricing, ...) | github.com/coreyhaines31/marketingskills |
| awesome-design-md | github.com/VoltAgent/awesome-design-md (SKILL.md wrapper added) |
| watch | github.com/bradautomates/claude-video (v0.3.2; needs `ffmpeg` and `yt-dlp`) |
| logo-design | github.com/kaankiziltug/logo-design-skill |
| ponytail, ponytail-review, ponytail-audit, ponytail-debt, ponytail-gain, ponytail-help | github.com/DietrichGebert/ponytail (skills only; plugin hooks not included) |
| last30days | github.com/mvanhorn/last30days-skill |
| graphify | github.com/safishamsi/graphify |
| Anthropic example skills (19; docx/pdf/pptx/xlsx/skill-creator/claude-api left out, already built in) | github.com/anthropics/skills |
| caveman (22) | github.com/JuliusBrussee/caveman |
| claude-seo (31, incl. Shopify extension) | github.com/AgriciDaniel/claude-seo |
| claude-blog (32) | github.com/AgriciDaniel/claude-blog |
| geo-seo (15) | github.com/zubair-trabzada/geo-seo-claude |
| open-seo (8) | github.com/Ryze-AI-Adgent/open-seo-mcp-skills |
| humanizer | github.com/blader/humanizer |
| ai-marketing / market-* (14) | github.com/zubair-trabzada/ai-marketing-claude |
| ai-marketing-skills (49) | github.com/ericosiu/ai-marketing-skills |
| claude-ads (34) | github.com/AgriciDaniel/claude-ads |
| ads-audit-* (17) | github.com/tapanshah/ads-audit-claude |
| social-media-skills (17) | github.com/charlie947/social-media-skills |
| hyperframes (9) | github.com/heygen-com/hyperframes |
| viral content (7) | github.com/vyralcontent/content-skills |
| remotion-* (14) | github.com/remotion-dev/skills |
| n8n-* (15) | github.com/czlonkowski/n8n-skills |
| browser-use (6) | github.com/browser-use/browser-use |
| knowledge-work plugins (160: small-business, sales, marketing, finance, legal, support, ops, product, design, data, HR, productivity, brand-voice) | github.com/anthropics/knowledge-work-plugins |
| hormozi audit (2) | github.com/viclaranja/hormozi-ai-skill |
| hormozi offer skills (18) | github.com/alexsmedile/hormozi-skills |
| cold-outreach (3) | github.com/rediumvex/hormozi-sales-cold-outreach-claude |
| llm-council | github.com/aiwithremy/claude-skills-llm-council |
| wondelai book-framework skills (66, duplicates removed) | github.com/wondelai/skills |

Subagents in `.claude/agents/` (97): business/product and research categories of github.com/VoltAgent/awesome-claude-code-subagents, and marketing, paid-media, product, sales and support of github.com/msitarzewski/agency-agents.

MCP servers in `.mcp.json` (no API key needed): Context7 (`@upstash/context7-mcp`), Playwright (`@playwright/mcp`), Shopify Dev (`@shopify/dev-mcp`).

Each upstream project keeps its own licence.
