#!/usr/bin/env python3
# Passe 2 de traduction FR des fragments chinois restants dans graph.html.
import os, re
SRC = os.path.expanduser("~/graphify/output/graph.html")
TR2 = [
    ("关系", "relation"),
    ("功能 ", "fonction "),
    ("功能", "fonction"),
    ("的点击", " de clics"),
    ("的", " de "),
    ("点击", "clic"),
    ("数", "nb"),
    ("数字", "chiffres"),
    ("数和被", " et citations"),
    ("数权重", " poids"),
    ("通常是", "sont généralement"),
    ("起点", "départ"),
    ("终点", "arrivée"),
    ("起点：", "Départ :"),
    ("终点：", "Arrivée :"),
    ("详情面板", "panneau de détails"),
    ("详情页元素", "éléments de la page de détails"),
    ("点击第二", "clic second"),
    ("点击第一", "clic premier"),
    ("点击两", "cliquez deux"),
    ("点击排行榜项即可跳转", "un élément du classement pour y aller"),
    ("橙色", "orange"),
    ("根据", "selon"),
    ("按钮", "bouton"),
    ("按", "appuyez"),
    ("影响力 ", "influence "),
    ("影响力", "influence"),
    ("孤岛", "îlot"),
    ("作为", "comme"),
    ("预览内容", "aperçu"),
    ("页面不需要底部按钮（点击排行榜项即可跳转）",
     "page n'a pas besoin de boutons en bas (cliquez un élément du classement pour y aller)"),
    ("面板", "panneau"),
    ("需要区", "distinguer"),
    ("门", ""),
    ("键", "clé"),
    ("都已", "tous"),
    ("计算每", "calcule chaque"),
    ("计算", "calcule"),
    ("被", "est"),
    ("表示工具", "indique l'outil"),
    ("自动推断。", "inférence auto."),
    ("类", "type"),
    ("算法", "algorithme"),
    ("简单规则）", "règle simple)"),
    ("筛选按钮", "bouton de filtre"),
    ("的核心", " central"),
    ("的关系。", " de relation."),
    ("点之间的", " entre les points"),
    ("激活", "actif"),
    ("添加标签和", "ajoute le tag et"),
    ("深色模式强制", "mode sombre impose"),
    ("每", "chaque"),
    ("橙色（更醒目）", "orange (plus visible)"),
    ("模糊效果 ", "effet flou "),
    ("模糊搜索 - 支持拼音首字母和部", "recherche floue - supporte initiales pinyin et par"),
    ("模式已开启 - 点击第一", "mode activé - cliquez le premier"),
    ("模式已开启", "mode activé"),
    ("模式已", "mode"),
    ("模式", "mode"),
    ("标签（不超过", "tag (max"),
    ("最短 ", "plus court "),
    ("最多", "max"),
    ("更大", "plus grand"),
    ("显示两个", "affiche deux"),
    ("日记", "journal"),
    ("日常", "quotidien"),
    ("动态渲染筛选按钮", "rendu dynamique des boutons de filtre"),
]
def main():
    with open(SRC, encoding="utf-8") as f:
        html = f.read()
    for zh, fr in TR2:
        if zh in html:
            html = html.replace(zh, fr)
    rem = len(re.findall(r'[\u4e00-\u9fff]', html))
    with open(SRC, "w", encoding="utf-8") as f:
        f.write(html)
    print("Caractères chinois restants:", rem)
if __name__ == "__main__":
    main()
