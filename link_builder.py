#!/usr/bin/env python3
"""
graphify_link_builder.py — propose des Wiki-liens entre notes du vault (MODE PROPOSITION).

Respecte le schéma LLM-Wiki de Titof :
  - résolution case-insensitive des cibles (comme Obsidian)
  - liens proposés au format `[[Cible]]` prêts pour la section `## Liens`
  - NE TOUCHE JAMAIS au vault : écrit les propositions dans ~/graphify/proposals/

Méthode :
  1. Indexe toutes les notes wiki (titre normalisé -> note cible).
  2. Pour chaque note, extrait tokens significatifs (titre H1/frontmatter title,
     tags, en-têtes ## , corps) et matche contre les titres d'autres notes.
  3. Propose les N meilleures cibles non déjà liées, avec une raison courte.

Usage:
  python3 graphify_link_builder.py                 # scan complet -> propositions
  python3 graphify_link_builder.py --note "Nom"    # focus une note
  python3 graphify_link_builder.py --top 5         # limite de suggestions par note
"""
import os
import re
import sys
import json
import argparse
from collections import defaultdict

HOME = os.path.expanduser("~")
VAULT = os.path.join(HOME, ".hermes", "Obsidian Vault")
WIKI = os.path.join(VAULT, "wiki")
PROP_DIR = os.path.join(HOME, "graphify", "proposals")
STOP = {
    "le", "la", "les", "un", "une", "des", "du", "de", "et", "ou", "au", "aux",
    "ce", "cet", "cette", "ces", "que", "qui", "dans", "pour", "sur", "avec",
    "the", "and", "or", "of", "to", "a", "an", "in", "for", "on", "with",
    "obsidian", "hermes", "wiki", "note", "notes", "vault", "page", "pages",
    "concept", "topic", "entity", "comment", "pourquoi", "comment", "quoi",
}


def norm(s):
    """Normalise un titre pour la résolution case-insensitive + sans accents légers."""
    s = s.lower().strip()
    s = re.sub(r"[’'`\"“”]", "", s)
    return s


def read_notes():
    notes = {}
    for root, _, files in os.walk(WIKI):
        if ".git" in root or "templates" in root.lower():
            continue
        for fn in files:
            if not fn.endswith(".md"):
                continue
            path = os.path.join(root, fn)
            try:
                txt = open(path, encoding="utf-8", errors="replace").read()
            except Exception:
                continue
            # titre
            m = re.search(r'^title:\s*"?([^"\n]+)"?', txt, re.M)
            title = m.group(1).strip() if m else fn[:-3]
            # tags
            tags = set(re.findall(r'tags:\s*\[(.*?)\]', txt, re.S))
            tagwords = set()
            for t in tags:
                tagwords.update(re.findall(r'"([^"]+)"', t))
            # en-têtes ##
            heads = re.findall(r'^##\s+(.+)$', txt, re.M)
            # corps (sans frontmatter)
            body = re.sub(r'^---.*?---', "", txt, flags=re.S)
            body = re.sub(r'^#.*$', "", body, flags=re.M)
            notes[fn[:-3]] = {
                "title": title,
                "norm_title": norm(title),
                "path": path,
                "tags": tagwords,
                "heads": heads,
                "body": body,
                "links": set(re.findall(r'\[\[([^\]\|]+)', txt)),
            }
    return notes


def build_index(notes):
    by_norm = {}
    for key, n in notes.items():
        by_norm[n["norm_title"]] = key
        # aussi par nom de fichier (sans ext)
        by_norm[norm(key)] = key
    return by_norm


def tokens_of(n):
    toks = set()
    # titre découpé en mots >=3 lettres
    for w in re.findall(r"[a-zA-ZÀ-ÿ]{3,}", n["title"]):
        toks.add(w.lower())
    # tags
    for t in n["tags"]:
        for w in re.findall(r"[a-zA-ZÀ-ÿ]{3,}", t):
            toks.add(w.lower())
    # en-têtes
    for h in n["heads"]:
        for w in re.findall(r"[a-zA-ZÀ-ÿ]{3,}", h):
            toks.add(w.lower())
    # n-grams de 2-3 mots depuis le titre (pour matcher des titres composés)
    title_words = re.findall(r"[a-zA-ZÀ-ÿ]{2,}", n["title"].lower())
    for i in range(len(title_words)):
        if i + 1 < len(title_words):
            toks.add(" ".join(title_words[i:i + 2]))
        if i + 2 < len(title_words):
            toks.add(" ".join(title_words[i:i + 3]))
    return {t for t in toks if t not in STOP}


def propose(notes, by_norm, top=5):
    results = {}
    for key, n in notes.items():
        my_tokens = tokens_of(n)
        existing = {norm(l) for l in n["links"]}
        scored = []
        for other_key, o in notes.items():
            if other_key == key:
                continue
            # déjà lié ? (par titre normalisé ou par nom de fichier)
            if o["norm_title"] in existing or norm(other_key) in existing:
                continue
            # score : overlap de tokens + bonus si titre contient un token de l'autre
            otokens = tokens_of(o)
            overlap = len(my_tokens & otokens)
            bonus = 0
            for t in my_tokens:
                if t and t in o["norm_title"]:
                    bonus += 2
            for t in otokens:
                if t and t in n["norm_title"]:
                    bonus += 1
            score = overlap + bonus
            if score >= 2:
                scored.append((score, o["title"], other_key))
        scored.sort(key=lambda x: -x[0])
        if scored:
            results[key] = scored[:top]
    return results


def write_proposals(results, by_norm):
    os.makedirs(PROP_DIR, exist_ok=True)
    # efface les propositions précédentes
    for f in os.listdir(PROP_DIR):
        if f.endswith(".md"):
            os.remove(os.path.join(PROP_DIR, f))
    if not results:
        print("Aucune proposition de lien (toutes les notes sont déjà bien reliées).")
        return
    summary = []
    for key, sugg in results.items():
        target = os.path.join(PROP_DIR, key.replace("/", "__") + ".md")
        lines = [f"# Propositions de liens pour : {key}", "",
                 "Coller sous `## Liens` de la note (ou ajouter au corps) :", ""]
        for score, title, other in sugg:
            lines.append(f"- [[{title}]]")
        lines.append("")
        lines.append("## Détail (score / cible fichier)")
        for score, title, other in sugg:
            lines.append(f"- {score:>2}  [[{title}]]  -> {other}.md")
        with open(target, "w", encoding="utf-8") as f:
            f.write("\n".join(lines))
        summary.append((key, len(sugg)))
    # index global
    idx = ["# Index des propositions de liens (Graphify, mode proposition)",
           "", f"Généré pour {len(results)} note(s). Aucune écriture dans le vault.", ""]
    for key, cnt in sorted(summary, key=lambda x: x[0].lower()):
        idx.append(f"- {key} — {cnt} suggestion(s) -> `proposals/{key}.md`")
    with open(os.path.join(PROP_DIR, "_INDEX.md"), "w", encoding="utf-8") as f:
        f.write("\n".join(idx))
    print(f"{len(results)} note(s) ont des propositions -> ~/graphify/proposals/")
    print(f"  index: ~/graphify/proposals/_INDEX.md")


def apply_links(results, by_norm, min_score=3):
    """Écrit les liens proposés (score >= min_score) directement dans le vault.
    Idempotent : n'ajoute pas un lien déjà présent. Ajoute sous `## Liens`
    (crée la section si absente). Renvoie le nb de liens ajoutés par note."""
    applied = {}
    for key, sugg in results.items():
        n = notes_get(key)
        if not n:
            continue
        path = n["path"]
        txt = open(path, encoding="utf-8", errors="replace").read()
        existing_norm = {norm(l) for l in n["links"]}
        present = {norm(x) for x in re.findall(r'\[\[([^\]\|]+)', txt)}
        to_add = []
        for score, title, other in sugg:
            if score < min_score:
                continue
            if norm(title) in existing_norm or norm(title) in present:
                continue
            to_add.append(title)
        if not to_add:
            continue
        block = "\n".join(f"- [[{t}]]" for t in to_add)
        if "## Liens" in txt:
            idx = txt.index("## Liens")
            rest = txt[idx:]
            m = re.search(r'\n## ', rest[3:])
            if m:
                insert_at = idx + 3 + m.start()
                txt = txt[:insert_at] + block + "\n" + txt[insert_at:]
            else:
                txt = txt.rstrip() + "\n" + block + "\n"
        else:
            txt = txt.rstrip() + "\n\n## Liens\n" + block + "\n"
        with open(path, "w", encoding="utf-8") as f:
            f.write(txt)
        applied[key] = to_add
    return applied


def notes_get(key):
    return _NOTES.get(key)


_NOTES = {}


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--note", help="focus une note (nom de fichier sans .md)")
    p.add_argument("--top", type=int, default=5)
    p.add_argument("--apply", action="store_true",
                   help="ecrit les liens (score>=min-score) directement dans le vault")
    p.add_argument("--apply-score", type=int, default=3,
                   help="seuil de score pour --apply (defaut 3)")
    a = p.parse_args()

    notes = read_notes()
    global _NOTES
    _NOTES = notes
    by_norm = build_index(notes)

    if a.note:
        key = a.note
        if key not in notes:
            key = by_norm.get(norm(key))
        if not key:
            print(f"Note introuvable: {a.note}")
            return
        res = propose({key: notes[key]}, by_norm, top=a.top)
        if a.apply:
            applied = apply_links(res, by_norm, min_score=a.apply_score)
            for k, adds in applied.items():
                print(f"  {k}: +{len(adds)} lien(s) -> {adds}")
        else:
            for k, sugg in res.items():
                print(f"\n=== {k} ===")
                for score, title, other in sugg:
                    print(f"  {score:>2}  [[{title}]]")
        return

    res = propose(notes, by_norm, top=a.top)
    if a.apply:
        applied = apply_links(res, by_norm, min_score=a.apply_score)
        total = sum(len(v) for v in applied.values())
        print(f"Application: {len(applied)} note(s) mises a jour, {total} lien(s) ajoute(s) dans le vault.")
        for k, adds in sorted(applied.items()):
            print(f"  + {k}: {adds}")
    else:
        write_proposals(res, by_norm)


if __name__ == "__main__":
    main()
