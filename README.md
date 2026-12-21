# TP1 - Projet Groupe 11

## C'est quoi le projet ?
Application de gestion du guichet du Port Autonome de Lomé. PARSING XML (DFU.XML) ET INSERTION MYSQL 
Elle permet de lire le fichier `DFU.xml`, d'extraire les informations du navire et des factures, et de les enregistrer dans la base de données `port_lome_db`.

## Technologies utilisées
- Python
- MySQL
- XML
- Git / GitHub

## Structure du projet
TP1_projet_guichet_pal_G11/
├── modeles.py            # Classes Facture et Paiement
├── db.py                 # Connexion à MySQL
├── parser.py             # Lecture et extraction du XML
├── importer.py           # Gestion de l'importation
├── tp1_main.py           # Programme principal
├── DFU.xml               # Fichier source xml
├── erreurs.log           # Fichier log qui contient les erreurs renvoyer par le programme
└── README.md

## Comment lancer le projet ?
1. Créer la base de données :
```sql```
CREATE DATABASE port_lome_db;

2. Créer les tables :
mysql -u root -p port_lome_db < sql/init.sql

3. Installer les dépendances :
pip install mysql-connector-python

4. Lancer l'importation :
python tp1_import_local.py


## Équipe - Groupe 11
ATTAH Hervé : Programme principal - Chef de groupe
FIOKOUNA Eyram : Parsing XML - Classe DFUParser
HADEN Fabrice : Modèles - Classes Facture et Paiement
TCHAKOROM ATCHA Ziade : Importation - Classe Importer
WOUWORGOU Gregoire : Base de données - Classe Database
