#!/usr/bin/env python3
# Nettoyage final des fragments de commentaires de code restants (53 -> ~0).
import os, re
OUT = os.path.expanduser("~/graphify/output/graph.html")
TR = [
    ("标签", "étiquette"),
    ("隐藏", "masqué"),
    ("请勿手动修改", "ne pas modifier manuellement"),
    ("自动生成", "généré automatiquement"),
    ("指", "= "),
    ("开始", "commence"),
    ("同", "même"),
    ("可退出", "quitte"),
    ("发现", "découvre"),
    ("双向", "bidirectionnel"),
    ("刷", "rafraîchit"),
    ("到", "->"),
    ("创建", "crée"),
    ("冷", "froid"),
    ("再", "à nouveau"),
    ("内置方法获取", "méthode interne pour"),
    ("任何", "aucun"),
    ("从", "depuis"),
    ("为", "est"),
    ("中提取", "extrait"),
    ("中", " dans "),
    ("两点间", "entre deux points"),
    ("下处理", "gère"),
    ("// Rendu dynamique filtrebouton（从 graphData 中提取partiestype）",
     "// Rendu dynamique des boutons de filtre (extrait les types de graphData)"),
    ("// CheminMode下处理Cheminsélection",
     "// Mode chemin - gère la sélection de chemin"),
    ("// trouveîlotNœud（Connexionnb为0）", "// trouve les îlots (0 connexion)"),
    ("<strong>Note :</strong>îlotest指aucun任何 Wiki LienConnexion de Note。",
     "<strong>Note :</strong>îlot = note sans aucun lien Wiki de connexion."),
    ("// Utilisation vis-network 内置方法获取 canvas",
     "// Utilise la méthode interne vis-network pour le canvas"),
    ("// 创建Exporter canvas（avec fond blanc）",
     "// Crée le canvas d'export (avec fond blanc)"),
    ("// Bleu(200) 到 Rouge(20)", "// Bleu(200) -> Rouge(20)"),
    ("Systèmevacalcule两点间 de <strong style=\"color: #5e6ad2;\">Plus court Wiki LienChemin</strong>",
     "Le système calcule entre deux points le <strong style=\"color: #5e6ad2;\">plus court chemin de liens Wiki</strong>"),
    ("indice：再 foisclic\"Chemin\"bouton可退出CheminMode",
     "indice : cliquez à nouveau \"Chemin\" pour quitter le mode chemin"),
    ("// 双向", "// bidirectionnel"),
    ("// Gris(冷) → Rouge(Pop.）", "// Gris(froid) -> Rouge(pop.)"),
    ("clicNœud开始enregistrementPop.°", "cliquez un nœud pour démarrer l'enregistrement de popularité"),
    ("// 同typeNœudsont généralementLiéRelation",
     "// les nœuds de même type sont généralement liés par relation"),
    ("🔗 Relation标签déjàAfficher - WikiLien/Citation/Dépendance/Lié",
     "🔗 Étiquettes de relation déjà visibles - Lien Wiki / Citation / Dépendance / Lié"),
    ("document.getElementById('status').innerHTML = '🔗 Relation标签déjà隐藏'",
     "document.getElementById('status').innerHTML = '🔗 Étiquettes de relation masquées'"),
    ("Type de relation inféré auto depuis la catégorie.WikiLienest Obsidian 中 de  [[Lien]]，Dépendance = outil/système ; 'lié' = association de même type de connaissance.",
     "Type de relation inféré auto depuis la catégorie. Lien Wiki = [[Lien]] dans Obsidian, Dépendance = outil/système ; 'lié' = association de même type."),
    ("// Ctrl/Cmd + R: 刷nouveauGraphe", "// Ctrl/Cmd + R : rafraîchit le graphe"),
]
def main():
    with open(OUT, encoding="utf-8") as f:
        html = f.read()
    for zh, fr in TR:
        if zh in html:
            html = html.replace(zh, fr)
    rem = len(re.findall(r'[\u4e00-\u9fff]', html))
    with open(OUT, "w", encoding="utf-8") as f:
        f.write(html)
    print("Caractères chinois restants:", rem)

if __name__ == "__main__":
    main()
