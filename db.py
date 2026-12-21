class Database:
    def __init__(self, host: str, user: str, password: str, database: str):
        # prend 4 paramètres (str) et ne renvoie rien

    def connecter(self) -> None:
        # ne prend aucun paramètre et ne renvoie rien, ouvre la connexion à la bd

    def executer_requete(self, requete: str, valeurs: tuple) -> int:
        # prend 2 paramètres, renvoie 1 nombre (int) = l'id inséré ou si la requette a echoué 0

    def fermer(self) -> None:
        # ne prend pas de paramètre, ne renvoie rien et ferme la connexion
      
