#!/usr/bin/env python3
"""Corrige les apostrophes françaises dans graph.html.

Approche regex globale SÛRE :
  \\b(\\w)'(\\w)\\b  ->  \\1’\\2   (apostrophe typographique U+2019)

Ne touche QUE les contractés fr (l'influence, d'aperçu, c'est, n'est,
s'il, l'aperçu, qu'il, j'ai...) car dans le code JS légitime les délimiteurs
' sont toujours suivis d'un opérateur (+ , ) ;) ou d'espace, JAMAIS d'une
lettre directement. Donc 'Aucun' (début de chaîne, précédé de '(') n'est
jamais matché. L'apostrophe U+2019 n'est pas un délimiteur JS -> 0 crash.
"""
import re, sys

CONTRACT = re.compile(r"(\w)'(\w)")


def fix(text: str) -> str:
    return CONTRACT.sub(r"\1’\2", text)


if __name__ == "__main__":
    src = sys.argv[1]
    t = open(src, encoding="utf-8").read()
    fixed = fix(t)
    open(src, "w", encoding="utf-8").write(fixed)
    print("Corrigé:", src, "| apostrophes contractées restantes (simples):",
          len(CONTRACT.findall(t)) - len(CONTRACT.findall(fixed)))
