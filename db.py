class Database:
    def __init__(self, host: str, user: str, password: str, database: str):
        # 4 paramètres (str), renvoie rien

    def connecter(self) -> None:
        # 0 paramètre, renvoie rien, ouvre la connexion

    def executer_requete(self, requete: str, valeurs: tuple) -> int:
        # 2 paramètres, renvoie 1 nombre (int) = l'id inséré ou 0

    def fermer(self) -> None:
        # 0 paramètre, renvoie rien, ferme la connexion
      
