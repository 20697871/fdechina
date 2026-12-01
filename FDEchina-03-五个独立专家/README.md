# FDEchina-03-五个独立专家（单独分发包）

每个 zip 是可**独立导入**的完整插件包：1 个专家定义 + `plugin.json` + 3 个配套技能。同名文件夹为解压后的源文件，便于在 GitHub 直接阅读。

| 包 | 专家 | 内置技能（编号-名称） |
|---|---|---|
| `FDEchina-niexiao-fde-d1-cognition.zip` | FDEchina·① 聂校FDE首席认知架构师 | 01-OKR目标拆解 / 02-周报 / 03-诊断 |
| `FDEchina-niexiao-fde-d2-profit.zip` | FDEchina·② 聂校FDE首席盈利架构师 | 04-ROI / 05-产品矩阵 / 06-激励分配 |
| `FDEchina-niexiao-fde-d3-method.zip` | FDEchina·③ 聂校FDE首席落地架构师 | 07-五维 / 08-WBS / 09-试点复盘 |
| `FDEchina-niexiao-fde-d4-tech.zip` | FDEchina·④ 聂校FDE首席技术架构师 | 10-技能萃取 / 11-智能体搭建 / 12-三套方案 |
| `FDEchina-niexiao-fde-d5-traffic.zip` | FDEchina·⑤ 聂校FDE首席流量架构师 | 13-IP定位 / 14-视频脚本 / 15-OPC |

**导入方式**
- 插件导入：下载 zip，直接导入 WorkBuddy / CodeBuddy。
- 手动安装：复制 `agents/*.md` 到 `~/.workbuddy/agents/`，复制 `skills/*/` 到 `~/.workbuddy/skills/`。

**与仓库其他目录的关系**
- 根目录 `agents/` + `skills/`：v3.4.0 全量导入包内的 5 专家 / 15 技能。
- `_单独导入包/专家-d*.zip`：全量包内的分发单元。
- 本目录：`2026-10-30` 版独立专家包，含 `plugin.json` 与每专家 3 个配套技能，作为独立分发单元追加，与上述目录**互不覆盖**。
