#!/usr/bin/env python3
"""Validation rapide du skill goal-granularizer.

Vérifie la structure et le contenu du skill pour les trois cas d'usage
décrits dans le SKILL.md.
"""

import pathlib
import re
import yaml

SKILL_PATH = pathlib.Path(__file__).resolve().parent / "SKILL.md"

def validate_frontmatter():
    content = SKILL_PATH.read_text()
    assert content.startswith("---"), "Le skill doit commencer par ---"
    m = re.search(r'\n---\s*\n', content[3:])
    assert m, "Frontmatter mal fermé"
    fm = yaml.safe_load(content[3:m.start()+3])
    assert "name" in fm, "Champ name manquant"
    assert fm["name"] == "goal-granularizer", f"Nom inattendu : {fm['name']}"
    assert "description" in fm, "Champ description manquant"
    assert len(fm["description"]) <= 60, f"Description trop longue : {len(fm['description'])} chars"
    assert fm["description"].endswith("."), "Description doit finir par un point"
    assert "version" in fm
    assert "author" in fm
    assert "platforms" in fm
    assert "metadata" in fm
    assert "tags" in fm["metadata"]["hermes"]
    print("[OK] Frontmatter valide")

def validate_body():
    content = SKILL_PATH.read_text()
    assert "## When to Use" in content
    assert "## Procedure" in content
    assert "## Vérification du skill" in content
    assert "## Exemple d'invocation" in content
    assert "## Limites" in content
    assert "GOAL IDÉAL" in content
    assert "confirmation" in content.lower()
    print("[OK] Structure du corps complète")

def validate_scenarios():
    content = SKILL_PATH.read_text()
    # Petit projet
    assert "quelques passes" in content or "petite amélioration" in content.lower()
    # Gros projet
    assert "gros projet" in content.lower() or "étapes lointaines" in content.lower()
    # Tests locaux vs intégration
    assert "intégration" in content.lower()
    print("[OK] Trois scénarios couverts")

if __name__ == "__main__":
    validate_frontmatter()
    validate_body()
    validate_scenarios()
    print("\n[VALIDÉ] Le skill goal-granularizer répond aux critères de structure.")
