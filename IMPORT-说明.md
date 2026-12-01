# 聂校FDE 全量导入包 v3.4.0（2026-11-25）

一个压缩包，含 **1 个专家团（v3.3.0）+ 5 位独立专家 + 15 套技能**。三种导入方式任选：

## 方式 A · 一次全导（推荐）
本 ZIP 解压后**根目录就是专家团插件**（无外层文件夹）：
`.codebuddy-plugin/plugin.json` + `settings.json` + `README.md` + `agents/`(5) + `skills/`(15) + `avatars/`(6)。
直接把**这个 ZIP 上传**到专家导入入口，即一次装入完整专家团（5 专家、15 技能全含）。

> Team 型专家要求 plugin root 下有 `.codebuddy-plugin/plugin.json` 与 `settings.json`。
> 本包两者都在根级，`settings.json` 内容 `{"agent": "niexiao-fde-d1-cognition"}` 与主 Agent 一致。

## 方式 B · 只装某一位专家
进入 `_单独导入包/`，里面有 5 个**完整独立插件** ZIP：
`专家-d1-cognition.zip`（认知）… `专家-d5-traffic.zip`（流量）。
每个都能单独上传导入，自带 plugin.json + settings.json + agents + 3 个技能 + 头像。

## 方式 C · 只装某一个技能
进入 `_单独导入包/`，`技能-01-okr.zip` … `技能-15-opc.zip` 共 15 个。
解压后把技能目录拷到 `~/.workbuddy/skills/` 即可。

## 自检
`python3 _单独导入包/validate.py <解压后的目录>` —— 全部 PASS 再导入。

## 版本
团 v3.3.0 ｜ 专家 ①v1.6.0 ②v1.4.2 ③v1.4.1 ④v1.5.1 ⑤v1.4.2 ｜ 技能 01–15 v1.3.x
根级 README.md 为三阶落地总纲（顺序不可倒置 / 不减员 / 一企一主 Agent）。
