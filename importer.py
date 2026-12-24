class Importer:
    def __init__(self, parser: DFUParser, db: Database):

        # 2 paramètres (objets), renvoie rien

        self.parser = parser
        self.db = db

    def lancer_importation(self) -> int:
        # 1. appelle parser.extraire_donnees()

        tuplerecup=self.parser.extraire_donnees()

        # 2. appelle db.executer_requete() pour chaque facture

        self.db.executer_requete('insert',tuplerecup)

        # 0 paramètre, renvoie 1 nombre (int) = nombre de lignes importées

        return len(tuplerecup)