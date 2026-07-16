#!/bin/bash
# Graphify — régénère le graphe de connaissances du vault Obsidian EN LECTURE SEULE.
# Ne touche JAMAIS au vault git (~/.hermes/'Obsidian Vault') : la sortie va dans ~/graphify/output.
# Usage: ~/graphify/refresh-graph.sh
set -e
cd "$(dirname "$0")/src"
python3 update_graph_html.py
echo "Graphe mis à jour -> file://$HOME/graphify/output/graph.html"
