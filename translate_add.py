#!/usr/bin/env python3
# Complément de traduction FR (morphèmes UI restants). Repart du backup pur.
import os, shutil, re
OUT = os.path.expanduser("~/graphify/output/graph.html")
BAK = OUT + ".zh.bak"
ADD = [
    ("图谱", "Graphe"),
    ("显示", "Afficher"),
    ("个", ""),
    ("度", "°"),
    ("追踪", "Tracé"),
    ("最短", "Plus court"),
    ("动态渲染筛选", "Rendu dynamique filtre"),
    ("起点", "Départ"),
    ("终点", "Arrivée"),
    ("详情", "Détails"),
    ("第二个", "second"),
    ("已开启", "activé"),
    ("清除", "Effacer"),
    ("状态", "État"),
    ("状态提示", "indicateurs"),
    ("模式", "Mode"),
    ("库", "base"),
    ("方式", "mode"),
    ("模型", "modèle"),
    ("新", "nouveau"),
    ("个人", "personnel"),
    ("差别影响", "impact différencié"),
    ("客观时间与意识时间", "temps objectif et temps de conscience"),
    ("创造力如何才能拥有", "comment acquérir la créativité"),
    ("瞬间", "instant"),
    ("灵光一现", "illumination"),
    ("飞跃", "bond"),
    ("顿悟", "illumination"),
    ("人", "personne"),
    ("沟通", "communication"),
    ("智慧", "sagesse"),
    ("认知", "cognition"),
    ("艺术", "art"),
    ("道理", "raison"),
    ("悲剧", "tragédie"),
    ("世界", "monde"),
    ("真正", "véritable"),
    ("听见", "entendre"),
    ("转变", "transformation"),
    ("长出来", "émerger"),
    ("之争", "conflit"),
    ("智慧之境", "royaume de la sagesse"),
    ("你", "vous"),
    ("什么", "que"),
    ("最大", "max"),
    ("这个", "ce"),
    ("知识图谱 - ", "Graphe de connaissances - "),
    ("知识图谱", "Graphe de connaissances"),
]
def main():
    shutil.copy(BAK, OUT)
    with open(OUT, encoding="utf-8") as f:
        html = f.read()
    # appliquer d'abord translate_def via import
    import importlib.util
    spec = importlib.util.spec_from_file_location("td", os.path.join(os.path.dirname(BAK), "..", "translate_def.py"))
    # translate_def already ran? non. On ré-applique son TR puis ADD.
    # Pour simplifier: réexécuter translate_def.logique
    html = apply_def(html)
    for zh, fr in ADD:
        if zh in html:
            html = html.replace(zh, fr)
    rem = len(re.findall(r'[\u4e00-\u9fff]', html))
    with open(OUT, "w", encoding="utf-8") as f:
        f.write(html)
    print("Caractères chinois restants:", rem)
    print("Title:", re.search(r'<title>([^<]*)</title>', html).group(1))

def apply_def(html):
    # réimporte TR depuis translate_def
    import translate_def
    for zh, fr in translate_def.TR:
        if zh in html:
            html = html.replace(zh, fr)
    return html

if __name__ == "__main__":
    main()
