#!/usr/bin/env python3
"""« Et le téléphone ? » : les mêmes voix et le même procédé que ../reputation/tele/outils/voix.py, avec le texte de ce film."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "reputation", "tele", "outils"))
noms = sys.argv[1:]; sys.argv = sys.argv[:1] + ["--rien"]
import importlib.util
s = importlib.util.spec_from_file_location("voix_tele", os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "reputation", "tele", "outils", "voix.py"))
V = importlib.util.module_from_spec(s); src = open(s.origin).read().rsplit("\nfor n in", 1)[0]
V.__file__ = s.origin; exec(compile(src, s.origin, "exec"), V.__dict__)
V.ICI = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
V.CORPS = ["Planity, c'est pratique. Sauf quand le téléphone sonne.",
           "T'as les mains dans une couleur. Troisième appel raté. Elle ira chez la voisine.",
           "Vokio décroche à ta place, vingt-quatre heures sur vingt-quatre. Il note la demande, et toi, tu as le résumé."]
V.FIN = dict.fromkeys("hf", "Vokio décroche. Même quand t'as les mains prises.")
for n in noms or V.VOIX: V.prise(n)
