
import copy
from Partie1 import JournalCapteur

def resoudre_divergence(journal_a, journal_b):
    if len(journal_a.mesures) >= len(journal_b.mesures):
        return journal_a
    else:
        return journal_b


journal_a = JournalCapteur()
journal_a.ajouter_mesure("Temp=25")
journal_a.ajouter_mesure("Temp=26")

journal_b = copy.deepcopy(journal_a)

journal_a.ajouter_mesure("Temp=27")
journal_a.ajouter_mesure("Temp=28")

journal_b.ajouter_mesure("Temp=30")

print("Test 1 : Longueurs differentes")

resultat = resoudre_divergence(journal_a, journal_b)

print("Journal A :", len(journal_a.mesures), "mesures")
print("Journal B :", len(journal_b.mesures), "mesures")
print("Journal retenu :", "A" if resultat is journal_a else "B")


journal_b.ajouter_mesure("Temp=31")

print("\nTest 2 : Meme longueur")

resultat = resoudre_divergence(journal_a, journal_b)

print("Journal A :", len(journal_a.mesures), "mesures")
print("Journal B :", len(journal_b.mesures), "mesures")
print("Journal retenu :", "A" if resultat is journal_a else "B")
