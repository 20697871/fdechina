# 聂校FDE企业AI落地专家

15 个企业 AI 落地 Skill 合集。覆盖目标拆解 → 企业诊断 → ROI 测算 → 产品匹配 → 分成核算 → 五维判定 → WBS 排期 → 试点复盘 → 经验萃取 → Agent 搭建 → 三套程序 → IP 定位 → 获客剧本 → OPC 分工的完整交付链路。

- 作者：聂校（中科润AI）
- 版本：v1.1.0（2026-10-27）
- 适用：WorkBuddy / Claude Code / Codex / Cursor 等支持 SKILL.md 的 Agent

## 技能清单

| # | 中文名 | 英文名 | 目录 | 版本 |
|---|---|---|---|---|
| 01 | FDE目标与KPI拆解 | FDE OKR & KPI Builder | `skills/niexiao-fde-01-okr` | 1.0.2 |
| 02 | FDE项目周报驾驶舱 | FDE Weekly Report Cockpit | `skills/niexiao-fde-02-weekly-report` | 1.0.2 |
| 03 | FDE企业诊断 | FDE Enterprise Diagnosis | `skills/niexiao-fde-03-diagnosis` | 1.0.2 |
| 04 | FDE项目ROI测算 | FDE ROI Calculator | `skills/niexiao-fde-04-roi` | 1.0.2 |
| 05 | FDE产品矩阵售卖 | FDE Product Matrix | `skills/niexiao-fde-05-product-matrix` | 1.1.0 |
| 06 | FDE增量分成核算 | FDE Incremental Share Split | `skills/niexiao-fde-06-incentive-split` | 1.0.2 |
| 07 | FDE业务五维判定 | FDE Five-Dimension Scoring | `skills/niexiao-fde-07-five-dimension` | 1.0.2 |
| 08 | FDE任务WBS拆解 | FDE WBS Breakdown | `skills/niexiao-fde-08-wbs` | 1.0.2 |
| 09 | FDE试点复盘 | FDE Pilot Review | `skills/niexiao-fde-09-pilot-review` | 1.0.2 |
| 10 | FDE岗位经验萃取 | FDE Skill Extraction | `skills/niexiao-fde-10-skill-extract` | 1.0.2 |
| 11 | FDE专家Agent搭建 | FDE Agent Builder | `skills/niexiao-fde-11-agent-builder` | 1.0.2 |
| 12 | FDE三套程序打通 | FDE Three Programs | `skills/niexiao-fde-12-three-program` | 1.0.2 |
| 13 | FDE个人IP定位 | FDE IP Positioning | `skills/niexiao-fde-13-ip-positioning` | 1.0.2 |
| 14 | FDE获客剧本 | FDE Lead-Gen Scripts | `skills/niexiao-fde-14-video-script` | 1.0.2 |
| 15 | FDE搭档分工分润 | FDE OPC Collaboration | `skills/niexiao-fde-15-opc` | 1.0.2 |

完整触发词、产品线目录、变更记录见 [`00-索引.md`](00-索引.md)。

## 安装

**单包安装**：下载 `packages/` 下对应 zip，技能库 GUI 直接导入。

**批量安装**：

```bash
for f in packages/niexiao-fde-*.zip; do unzip -oq "$f" -d ~/.workbuddy/skills/; done
```

zip 顶层已含技能目录，不要再嵌套一层。`niexiao-fde-02-weekly-report.zip` 与 `niexiao-fde-02-weekly-report-v1.0.2.zip` 内容完全相同，二选一。

## 05 号技能怎么用

- 「XX 企业该推哪个产品」→ 按匹配规则表命中主推 + 备选
- 「XX 多少钱 / 有没有折扣」→ 按产品总表报价，**不打折**
- 「能不能再卖点别的」→ 走交叉销售路径
- 「客户要独家 / 要保证涨粉」→ 按错配红线与异议处理应答

## 统一纪律

用AI不缺客户，熟人同价，到账开干。不打折、不赊账、不承诺涨粉/成交额。

## v1.1.0 变更

05 号技能升级为 11 条产品线全量目录（A 区域合作 / B 企业服务 / C 教育培训），新增 11 类客户画像匹配、6 条错配红线、交叉销售路径。专家 Agent 同步升级 1.0.2 → 1.1.0。
