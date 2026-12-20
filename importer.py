class Importer:
    def __init__(self, parser: DFUParser, db: Database):
        # 2 paramètres (objets), renvoie rien

    def lancer_importation(self) -> int:
        # 0 paramètre, renvoie 1 nombre (int) = nombre de lignes importées
        # 1. appelle parser.extraire_donnees()
        # 2. appelle db.executer_requete() pour chaque facture
      
