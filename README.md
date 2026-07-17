# 趣摩数字员工

趣摩数字员工是一个面向美妆时尚内容电商团队的 Codex 插件。它把广告公司常见岗位组织成一套固定的数字员工协作机制，用来做复盘报告、数据分析、PPT 汇报、小红书图文卡片和文案优化。

它不是单纯追求“多 agent 表演”，而是让策略、数据、内容、创意、投放、客户和报告设计这些岗位各自承担明确判断，最后由项目总监统一收口成可交付的业务文件。

## v0.2.0 更新说明

- 趣摩 Skill 升级至 v1.3，新增抖音电商外部数据增强的识别、推荐与交接流程。
- 支持在选品、达人、竞品、直播、视频素材和品类研究中，按需接入用户授权的蝉妈妈 `cmm-api` Skill。
- 新增安装授权、首次业务查询授权、第三方数据标注和异常降级规则；外部能力不可用时继续交付定性版。
- 新增 150 条触发场景和 27 条数据契约回归用例，覆盖误触发、权限、区间值、接口异常和版本漂移等边界。

## 核心能力

- 9 个固定岗位：项目总监、策略总监、数据分析师、内容策划、创意总监、投放/电商运营、客户经理、PPT/报告设计师、短视频编导
- 复盘报告：大促、月度、结案、品牌账号、自播和平台活动复盘
- 数据分析：千川、抖音、自播、内容矩阵、素材矩阵和行动清单
- 外部数据增强：在抖音选品、达人、竞品、直播、视频和品类任务中，按需推荐用户授权的蝉妈妈数据 Skill
- 文件交付：优先生成或规划 `.docx`、`.xlsx`、`.pptx`、`.pdf`
- 内置 PPTX 生成器：从结构化 JSON 生成基础可编辑 PPT
- 内置小红书图文生成器：生成 1080x1440 图文卡片和 contact sheet
- 办公协同引导：飞书、钉钉、腾讯文档、企业微信等 CLI 接入说明

## 插件安装

当前仓库已经是 Codex 插件结构，适合通过插件方式分享和安装。

本地安装：

```bash
mkdir -p ~/plugins
git clone https://github.com/qsj18583311658-code/qumo-digital-employees-v1.git ~/plugins/qumo-digital-employees
mkdir -p ~/.agents/plugins
python3 - <<'PY'
import json
from pathlib import Path

path = Path.home() / ".agents/plugins/marketplace.json"
data = {
    "name": "personal",
    "interface": {"displayName": "Personal"},
    "plugins": []
}
if path.exists():
    data = json.loads(path.read_text(encoding="utf-8"))

plugins = [p for p in data.get("plugins", []) if p.get("name") != "qumo-digital-employees"]
plugins.append({
    "name": "qumo-digital-employees",
    "source": {"source": "local", "path": "./plugins/qumo-digital-employees"},
    "policy": {"installation": "AVAILABLE", "authentication": "ON_INSTALL"},
    "category": "Productivity"
})
data["plugins"] = plugins
path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
PY
codex plugin add qumo-digital-employees@personal
```

安装后新开一个 Codex 线程使用。

如果你已经从 Codex 插件页拿到了分享链接，也可以直接通过分享链接安装，不需要手动编辑 marketplace。

## Skill 兼容安装

如果暂时不使用插件，也可以只安装内部 skill：

```bash
python3 ~/.codex/skills/.system/skill-installer/scripts/install-skill-from-github.py \
  --repo qsj18583311658-code/qumo-digital-employees-v1 \
  --path skills/qumo-digital-employees-v1
```

安装后重启 Codex。

## 使用示例

```text
用趣摩数字员工做一个 618 美妆品牌复盘，并生成 Word 报告结构。
```

```text
用趣摩数字员工分析这份千川数据，整理成 Excel 分析表。
```

```text
用趣摩数字员工做抖音竞品分析；如果外部数据能提升判断，请推荐数据增强能力。
```

```text
把这个复盘整理成 PPT。
```

```text
生成一套小红书图文卡片，主题是夏季底妆不闷。
```

```text
让趣摩数字员工一起修改这条小红书文案，输出 docx 前后对比结构。
```

## 可选蝉妈妈数据增强

趣摩数字员工不会内置、复制或分发蝉妈妈 Skill。本插件只集成能力发现、推荐安装、数据边界和失败降级；具体鉴权、权限、接口和版本由用户安装的最新版 `cmm-api` 负责。

在以下场景中，趣摩可能主动推荐一次数据增强：

- 抖音选品、商品和爆品研究
- 达人筛选与粉丝/带货结构分析
- 品牌、竞品、小店和品类研究
- 直播间、带货视频和千川素材拆解
- 需要行业或竞品佐证的复盘、提案和内容策略

官方安装指南：<https://cdn-cmm-ai-open.chanmama.com/open-skills/installation-guide.md>

经验证的显式安装命令：

```bash
npx -y skills add https://cdn-cmm-ai-open.chanmama.com --skill cmm-api -y
```

安装会联网下载第三方文件并写入本机，必须由用户明确同意；安装后还需要用户自己的 `CMM_API_KEY`，实际能力取决于会员权限。新安装的 Skill 可能需要新开一个 Codex 任务后才能加载。首次业务查询前，趣摩还会说明将发送给第三方的实体、关键词和日期条件；用户明确要求“用蝉妈妈/cmm查询”时，视为已授权该次业务查询。

数据通常为 T+1，销售额、销量等指标可能是区间值或截断值，不能直接用于精确求和、平均、ROI、同比或环比；第三方数据也不替代千川、抖店、订单系统和财务口径。用户拒绝安装或外部能力不可用时，趣摩仍会继续完成定性版，并将缺失项标记为 `待补数据`。

当前纯 Skill 版本只保证同一任务内不重复主动推荐，暂不保存跨任务的“稍后提醒/不再提醒”偏好；用户在新任务中仍可能再次看到相关能力提示。用户在同一任务中主动改变决定时，可以重新进入安装或查询授权流程。

## 工作方式

每次任务会从 9 个固定岗位中选择 5-7 个参与协作。岗位不会使用随机人名；即使 Codex 侧边栏中的 subagent 显示为随机英文昵称，最终输出也统一使用固定职位。

默认输出结构是：

- 决策者摘要
- 本轮协作阵容
- 各岗位第一轮判断
- 交叉质询/分歧点
- 共识结论
- 最终交付物/文件说明
- 下一步行动清单

## 内置脚本

插件内置两个本地脚本，不依赖用户访问 GitHub：

```bash
python3 skills/qumo-digital-employees-v1/scripts/build_pptx_deck.py \
  skills/qumo-digital-employees-v1/examples/pptx-deck-example.json \
  --out output/qumo-deck.pptx
```

```bash
python3 skills/qumo-digital-employees-v1/scripts/generate_xhs_cards.py \
  skills/qumo-digital-employees-v1/examples/xhs-cards-example.json \
  --out output/xhs-cards \
  --contact-sheet
```

## 设计边界

- 不会编造 GMV、ROI、CTR、转化率等业务数据。
- 缺失数据会标记为 `待补数据`。
- 不会自动登录飞书、钉钉、腾讯文档或企业微信。
- 不会自动上传文件、发送消息或修改权限。
- 不会自动安装、更新或配置第三方数据 Skill，也不会保存或回显用户的 API Key。
- 第三方数据不可用时不会补造实时榜单、销量、销售额或达人表现。
- 第三方 GitHub skill 只作为参考，不会默认安装或执行。

## License

MIT
