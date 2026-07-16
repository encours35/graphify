#!/usr/bin/env python3
# Passe 3 finale — fragments résiduels (surtout commentaires de code).
import os, re
SRC = os.path.expanduser("~/graphify/output/graph.html")
TR3 = [
    ("动态渲染筛选", "rendu dynamique filtre"),
    ("第二", "second"),
    ("第一", "premier"),
    ("核心", "central"),
    ("无", "sans"),
    ("提示", "indice"),
    ("推断", "inférence"),
    ("工具函", "fonction outil"),
    ("字", "caractère"),
    ("和", " et "),
    ("发现", "découvrir"),
    ("包含图谱和状态提示", "contient graphe et état"),
    ("为", "est"),
    ("个", ""),
    ("页面不需要底部", "page sans boutons bas"),
    ("量排序", "tri par quantité"),
    ("连线代表不同", "arêtes représentent différents"),
    ("返回", "retourne"),
    ("越高", "plus élevé"),
    ("英文", "anglais"),
    ("工具函数：截断节点标签（不超过", "fonction: tronque le label (max"),
    ("个中文字符）", "caractères)"),
    ("按节点数量排序（多的在前）", "tri par nb de nœuds (plus en premier)"),
    ("连线代表不同类型：依赖表示", "arêtes = types: dépendance ="),
    ("颜色越高表示该知识点", "couleur plus haute = point de connaissance"),
    ("越重要。深色", "plus important. Sombre"),
    ("灰色表示", "gris indique"),
    ("表示该笔记是", "indique que la note est"),
    ("类型。", "type."),
    ("核心知识", "connaissance centrale"),
    ("笔记。", "note."),
    ("工具", "outil"),
    ("函数", "fonction"),
    ("短路径", "court chemin"),
    ("之间", "entre"),
    ("超过", "dépasse"),
    ("中文字符", "caractères chinois"),
    ("节点标签", "label du nœud"),
    ("截断", "tronque"),
    ("表示", "indique"),
    ("不同类型", "différents types"),
    ("依赖", "dépendance"),
    ("颜色", "couleur"),
    ("重要", "important"),
    ("笔记", "note"),
    ("类型", "type"),
]
def main():
    with open(SRC, encoding="utf-8") as f:
        html = f.read()
    for zh, fr in TR3:
        if zh in html:
            html = html.replace(zh, fr)
    rem = len(re.findall(r'[\u4e00-\u9fff]', html))
    with open(SRC, "w", encoding="utf-8") as f:
        f.write(html)
    print("Caractères chinois restants:", rem)
if __name__ == "__main__":
    main()
