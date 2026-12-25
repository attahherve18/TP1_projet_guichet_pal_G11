class Importer:
    from parser import DFUParser
    from db import Database
    #definition du constructeur par defaut de la classe Importer
    def __init__(self, parser: DFUParser, db: Database):
        #importation des deux classes parser et db

        self.parser = parser
        self.db = db

    #definition de lancer_importation qui permettra d'inserer les information dans laa base de donnée et renvoie le nombre de ligne inserer

    def lancer_importation(self) -> int:

        tupleliste = self.parser.extraire_donnees()

        nb_ligne=0

        for tupleuniq in tupleliste:

            insert='insert into factures_dfu  VALUES (?)'

            self.db.executer_requete(insert,tupleuniq)

        #pour compter le nombre de lignes injecter dans la bd nous verifirons d'abord si la requete a marcher puis nous compterons les reussites

            if self.db.executer_requete!=0:

                nb_ligne +=1

        return nb_ligne