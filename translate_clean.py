#!/usr/bin/env python3
# Traduction FR propre en UNE passe (graph.html restauré depuis backup zh).
# Traite : commentaires de code (// et /* */) + chaînes de texte.
import os, re

SRC = os.path.expanduser("~/graphify/output/graph.html")

# --- Commentaires de code (ligne complète, partie après // ou /* ) ---
COMMENTS = {
    "/* Canvas Container: 包含图谱和状态提示 */": "/* Canvas Container: contient le graphe et les indicateurs d'état */",
    "/* Status Bar - 在 canvas 内部左上角 */": "/* Status Bar - en haut à gauche dans le canvas */",
    "/* 半透明背景 */": "/* fond semi-transparent */",
    "/* 模糊效果 */": "/* effet flou */",
    "/* 默认隐藏，有数据时显示 */": "/* caché par défaut, affiché si données */",
    "/* 居中显示 */": "/* centré */",
    "// 自动生成 - 请勿手动修改": "// Généré automatiquement - ne pas modifier manuellement",
    "// 工具函数：根据背景颜色返回合适的文字颜色（反转原则）": "// Fonction utilitaire : renvoie la couleur de texte selon le fond (principe d'inversion)",
    "// 浅色背景返回深色文字，深色背景返回浅色文字": "// fond clair -> texte foncé, fond sombre -> texte clair",
    "// RGB 亮度阈值": "// seuil de luminance RGB",
    "// 如果是预定义的浅色，返回深色文字": "// si couleur claire prédéfinie, renvoie texte foncé",
    "// 深色文字": "// texte foncé",
    "// 尝试解析 RGB 值": "// tente de parser la valeur RGB",
    "// 浅色文字": "// texte clair",
    "// 工具函数：截断节点标签（不超过12个中文字符）": "// Fonction utilitaire : tronque le label du nœud (max 12 caractères)",
    "// 最多12个中文字": "// max 12 caractères",
    "// 分类名称翻译（英文 → 中文）": "// Traduction des noms de catégorie (anglais -> français)",
    "// 未找到则返回原名称": "// sinon renvoie le nom d'origine",
    "// 动态渲染筛选按钮（从 graphData 中提取分类）": "// Rendu dynamique des boutons de filtre (extrait les catégories de graphData)",
    "// 提取所有唯一分类": "// extrait toutes les catégories uniques",
    "// 按节点数量排序（多的在前）": "// tri par nb de nœuds (plus en premier)",
    "// 生成筛选按钮 HTML（简洁，无数量）": "// génère le HTML des boutons de filtre (simple, sans nombre)",
    "// 篮选按钮点击处理（调用 applyFilter + 更新按钮状态 + 更新样式）": "// Gestion du clic filtre (appelle applyFilter + maj état bouton + maj style)",
    "// 更新按钮激活状态和样式": "// maj de l'état actif et du style du bouton",
    "// 激活状态样式：Linear indigo 高亮（不受主题影响）": "// style actif : surbrillance indigo Linear (indépendante du thème)",
    "// 普通状态样式：根据当前主题设置": "// style normal : selon le thème courant",
    "// 调用现有的筛选函数": "// appelle la fonction de filtre existante",
    "// 兼容旧函数名": "// compatibilité ancien nom de fonction",
    "// 节点点击事件 - 显示详情或路径选择": "// clic nœud - affiche détails ou sélection de chemin",
    "// 路径模式下处理路径选择": "// gestion sélection chemin en mode chemin",
    "// 节点双击事件 - 直接跳转Obsidian": "// double-clic nœud - ouverture directe Obsidian",
    "// 构建Obsidian URL": "// construit l'URL Obsidian",
    "// 筛选功能": "// fonction de filtrage",
    "// 增强搜索功能 - 支持模糊搜索和高亮": "// recherche améliorée - floue + surbrillance",
    "// 防抖处理": "// anti-rebond",
    "// 模糊搜索 - 支持拼音首字母和部分匹配": "// recherche floue - initiales pinyin + match partiel",
    "// 拼音首字母转换（简化版）": "// conversion initiales pinyin (version simple)",
    "// 更新统计面板（Linear style - simplified）": "// maj panneau stats (style Linear - simplifié)",
    "// ========== 孤岛检测功能 ==========": "// ========== Détection d'îlots ==========",
    "// 统计每个节点的连接数": "// compte les connexions par nœud",
    "// 找出孤岛节点（连接数为0）": "// trouve les nœuds îlots (0 connexion)",
    "// 高亮显示孤岛节点": "// met en surbrillance les nœuds îlots",
    "// 孤岛节点更大": "// nœud îlot plus gros",
    "// 更新状态": "// maj état",
    "// 显示孤岛列表": "// affiche la liste des îlots",
    "// 显示孤岛列表": "// affiche la liste des îlots",
    "// 添加说明注释": "// ajoute des notes explicatives",
    "// 更新详情面板显示孤岛列表": "// maj panneau détails avec liste îlots",
    "// 使用 CSS class 控制显示（Linear style）": "// contrôle l'affichage via classe CSS (style Linear)",
    "// 聚焦到特定节点": "// focus sur un nœud précis",
    "// ========== 导出PNG功能 ==========": "// ========== Export PNG ==========",
    "// 显示导出进度": "// affiche la progression de l'export",
    "// 使用 vis-network 内置方法获取 canvas": "// utilise la méthode interne vis-network pour le canvas",
    "// 创建导出 canvas（带白色背景）": "// crée le canvas d'export (fond blanc)",
    "// 绘制白色背景": "// dessine le fond blanc",
    "// 绘制图谱内容": "// dessine le contenu du graphe",
    "// 添加水印/标题": "// ajoute filigrane/titre",
    "// 转换为 PNG 并下载": "// convertit en PNG et télécharge",
    "// ========== 节点影响力分析 ==========": "// ========== Analyse d'influence ==========",
    "// 计算每个节点的连接数和被引用次数": "// calcule connexions + citations par nœud",
    "// 被引用次数（作为目标节点）": "// nb de citations (comme nœud cible)",
    "// 计算影响力分数": "// calcule le score d'influence",
    "// 影响力 = 连接数权重 * 0.4 + 被引用权重 * 0.6": "// influence = poids connexions * 0.4 + poids citations * 0.6",
    "// 按影响力排序": "// tri par influence",
    "// 更新图谱显示 - 大小和颜色反映影响力": "// maj affichage - taille/couleur = influence",
    "// 蓝色(200) 到 红色(20)": "// bleu(200) -> rouge(20)",
    "// 显示影响力排行榜": "// affiche le classement d'influence",
    "// 显示影响力排行榜": "// affiche le classement d'influence",
}

# --- Chaînes de texte (entre quotes/backticks) ---
STRINGS = {
    "个节点": "nœuds",
    "项目": "Projet",
    "通用": "Général",
    "系统": "Système",
    "知识": "Connaissances",
    "架构": "Architecture",
    "Graphify 知识图谱 - ": "Graphify - Graphe de connaissances - ",
    "步连接": "étapes de connexion",
    "节点, ": "nœuds, ",
    "边": "arêtes",
    "🔗 关系标签已隐藏": "🔗 Étiquettes de relation masquées",
    "🔗 关系标签已显示 - Wiki链接/引用/依赖/相关": "🔗 Étiquettes visibles - Liens Wiki / Citations / Dépendances / Liés",
    "需要添加 Wiki 链接": "Ajoutez des liens Wiki",
    "集成": "Intégration",
    "路径追踪": "Tracé de chemin",
    "起点": "Départ",
    "设计": "Conception",
    "终点": "Arrivée",
    "素材": "Ressources",
    "筛选按钮已动态渲染:": "Boutons de filtre rendus dynamiquement :",
    "研究": "Recherche",
    "知识连接方式": "Mode de liaison des connaissances",
    "知识热度统计": "Popularité des connaissances",
    "相关": "Lié",
    "点击图谱中的节点查看详情": "Cliquez un nœud pour voir les détails",
    "根节点": "Nœud racine",
    "最短路径": "Plus court chemin",
    "暂无预览内容": "Aucun aperçu",
    "日记": "Journal",
    "日常": "Quotidien",
    "无": "Aucun",
    "文档": "Documents",
    "操作说明": "Mode d'emploi",
    "扩展": "Extensions",
    "影响力排行榜": "Classement d'influence",
    "引用": "Citations",
    "工具": "Outils",
    "实现": "Implémentation",
    "发现 ": "Découvrir ",
    "创意": "Créatif",
    "分)": "parties)",
    "关系类型说明": "Légende des relations",
    "依赖": "Dépendance",
    "中继": "Relais",
    "个分类": "catégories",
    "点击次数: ": "Nb de clics : ",
    "Wiki链接": "Lien Wiki",
    "Top 10 热门知识": "Top 10 des connaissances populaires",
    "Top 10 核心知识节点": "Top 10 des nœuds centraux",
    "<span>●</span> 错误：": "<span>●</span> Erreur :",
    "<span>●</span> 路径长度：": "<span>●</span> Longueur du chemin :",
    "<span>●</span> 路径模式已开启 - 点击第一个节点": "<span>●</span> Mode chemin activé - cliquez le 1er nœud",
    "<span>●</span> 路径模式已关闭": "<span>●</span> Mode chemin désactivé",
    "<span>●</span> 起点：": "<span>●</span> Départ :",
    "<span>●</span> 终点：": "<span>●</span> Arrivée :",
    "<span>●</span> 筛选完成：": "<span>●</span> Filtrage terminé :",
    "<span>●</span> 热度记录已清除": "<span>●</span> Historique de popularité effacé",
    "<span>●</span> 热度统计 - 共记录 ": "<span>●</span> Popularité - enregistrements : ",
    "<span>●</span> 正在导出图谱...": "<span>●</span> Export du graphe...",
    "<span>●</span> 暗黑模式已开启": "<span>●</span> Mode sombre activé",
    "<span>●</span> 明亮模式已开启": "<span>●</span> Mode clair activé",
    " 个节点'": " nœuds'",
    "' 个节点'": "' nœuds'",
    "筛选完成：": "Filtrage terminé :",
    "搜索完成：": "Recherche terminée :",
    "搜索结果：": "Résultats :",
    "全部": "Tout",
    "图谱加载成功": "Graphe chargé",
    "初始化中...": "Initialisation...",
    "暂无点击记录": "Aucun clic enregistré",
    "节点标题": "Titre du nœud",
    "分类": "Catégorie",
    "在 Obsidian 打开": "Ouvrir dans Obsidian",
    "关闭": "Fermer",
    "孤岛检测": "Détection d'îlots",
    "影响力分析": "Analyse d'influence",
    "热度统计": "Popularité",
    "关系线说明": "Légende relations",
    "导出PNG": "Export PNG",
    "切换主题": "Changer thème",
    "搜索知识节点...": "Rechercher un nœud...",
    "路径模式已开启": "Mode chemin activé",
    "路径模式已关闭": "Mode chemin désactivé",
    "热度记录已清除": "Historique effacé",
    "暗黑模式": "Mode sombre",
    "明亮模式": "Mode clair",
    "知识图谱": "Graphe de connaissances",
    "创意": "Créatif",
    "操作Note": "Note d'action",
}

def main():
    with open(SRC, encoding="utf-8") as f:
        lines = f.readlines()

    out = []
    for line in lines:
        # 1) commentaires de code complets
        stripped = line.strip()
        if stripped in COMMENTS:
            out.append(line.replace(stripped, COMMENTS[stripped], 1))
            continue
        new = line
        # 2) commentaires partiels (// ... ou /* ... */ en fin de ligne)
        # traiter les // en fin de ligne
        if "//" in new:
            pre, _, com = new.partition("//")
            if com.strip() in COMMENTS:
                new = pre + "//" + COMMENTS["//" + com.strip()].lstrip("/")
            else:
                # traduire mot à mot les restes dans le commentaire
                for zh, fr in STRINGS.items():
                    if zh in com:
                        com = com.replace(zh, fr)
                new = pre + "//" + com
        # 3) /* ... */ en fin de ligne
        for zh, fr in STRINGS.items():
            if zh in new:
                new = new.replace(zh, fr)
        # 4) chaînes de texte
        for zh, fr in STRINGS.items():
            if zh in new:
                new = new.replace(zh, fr)
        out.append(new)

    html = "".join(out)
    rem = len(re.findall(r'[\u4e00-\u9fff]', html))
    with open(SRC, "w", encoding="utf-8") as f:
        f.write(html)
    print("Caractères chinois restants:", rem)

if __name__ == "__main__":
    main()
