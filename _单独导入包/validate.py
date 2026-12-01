# -*- coding: utf-8 -*-
"""FDE 导入包自检：python3 validate.py <解压后的目录>"""
import os, sys, json
root = sys.argv[1] if len(sys.argv) > 1 else "."
def err(m): print("[FAIL]", m); return 1
def ok(m): print("[PASS]", m); return 0
bad = 0
pj_path = os.path.join(root, ".codebuddy-plugin", "plugin.json")
if not os.path.isfile(pj_path):
    sys.exit(err("根级 .codebuddy-plugin/plugin.json 缺失"))
d = json.load(open(pj_path, encoding="utf-8"))
pjver = d.get("version")
# 必需字段
for k in ("name", "version", "agents", "skills", "expertType", "displayName", "avatar"):
    if k not in d: bad += err("plugin.json 缺字段 " + k)
# 引用路径存在
for a in d.get("agents", []):
    if not os.path.isfile(os.path.join(root, a.lstrip("./"))): bad += err("agent 缺失 " + a)
for s in d.get("skills", []):
    if not os.path.isfile(os.path.join(root, s.lstrip("./"), "SKILL.md")): bad += err("skill 缺失 " + s)
av = d.get("avatar", "")
if av and not os.path.isfile(os.path.join(root, av.lstrip("./"))): bad += err("avatar 缺失 " + av)
# Team 型 settings.json
if d.get("expertType") == "team":
    sp = os.path.join(root, "settings.json")
    if not os.path.isfile(sp):
        bad += err("Team 型缺根级 settings.json")
    else:
        st = json.load(open(sp, encoding="utf-8"))
        lead = d.get("agentName")
        if st.get("agent") != lead or lead != d.get("teamInfo", {}).get("leadAgent"):
            bad += err("settings.json.agent 与主 Agent 不一致")
        else:
            bad += ok("Team settings.json 与主 Agent 一致")
    if d.get("teamInfo", {}).get("leadAgent") not in [os.path.basename(a)[:-3] for a in d.get("agents", [])]:
        bad += err("teamInfo.leadAgent 不在 agents 中")
# 展示字数
dd = d.get("displayDescription", {})
if len(dd.get("zh", "")) > 100: bad += err("displayDescription.zh 超 100 字")
if len(dd.get("en", "")) > 300: bad += err("displayDescription.en 超 300 字符")
# 单专家/团结构小结
bad += ok("plugin.json 合法：name=%s version=%s type=%s agents=%d skills=%d" % (
    d.get("name"), pjver, d.get("expertType"), len(d.get("agents", [])), len(d.get("skills", []))))
print("-" * 56)
print("结论：", "全部通过，可导入" if bad == 0 else "存在 %d 项错误" % bad)
sys.exit(1 if bad else 0)
