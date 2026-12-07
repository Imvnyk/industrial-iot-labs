
import hashlib
import time


class Mesure:
    def __init__(self, index, donnees, hash_precedent):
        self.index = index
        self.timestamp = time.time()
        self.donnees = donnees
        self.hash_precedent = hash_precedent
        self.hash = self.calculer_hash()

    def calculer_hash(self):
        contenu = f"{self.index}{self.timestamp}{self.donnees}{self.hash_precedent}"
        return hashlib.sha256(contenu.encode()).hexdigest()

    def __repr__(self):
        return (
            f"Mesure #{self.index} | "
            f"hash={self.hash[:12]}... | "
            f"prec={self.hash_precedent[:12]}..."
        )


class JournalCapteur:
    def __init__(self):
        self.mesures = [self.creer_mesure_origine()]

    def creer_mesure_origine(self):
        return Mesure(0, "Origine capteur", "0" * 64)

    def derniere_mesure(self):
        return self.mesures[-1]

    def ajouter_mesure(self, donnees):
        nouvelle = Mesure(
            len(self.mesures),
            donnees,
            self.derniere_mesure().hash
        )
        self.mesures.append(nouvelle)

    def journal_est_valide(self):
        for i in range(1, len(self.mesures)):
            courante = self.mesures[i]
            precedente = self.mesures[i - 1]

            if courante.hash_precedent != precedente.hash:
                return False

            if courante.hash != courante.calculer_hash():
                return False

        return True


if __name__ == "__main__":
    mesure_origine = Mesure(0, "Temp=23.4°C", "0" * 64)

    print(mesure_origine)
    print("Horodatage :", mesure_origine.timestamp)
    print("Hash complet :", mesure_origine.hash)

    journal = JournalCapteur()

    journal.ajouter_mesure("Temp=23.4°C")
    journal.ajouter_mesure("Temp=24.0°C")
    journal.ajouter_mesure("Temp=25.2°C")
    journal.ajouter_mesure("Temp=26.1°C")

    for mesure in journal.mesures:
        print(mesure)

    print("Journal valide :", journal.journal_est_valide())

    journal.mesures[2].donnees = "Temp=99°C"

    print("Journal valide après modification :", journal.journal_est_valide())
