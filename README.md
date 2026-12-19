# Chatbot analytique – KIT Financial Partners

## Présentation

Ce projet consiste à développer un chatbot analytique permettant de consulter facilement certaines informations métier de KIT Financial Partners.

L'utilisateur peut poser des questions en français sur les contrats, les clients et les primes d'assurance. Le chatbot interroge une base de données PostgreSQL et fournit des réponses simples à partir des informations disponibles.

Le projet utilise actuellement des données fictives pour les tests.

## Technologies utilisées

- Python
- Flask
- PostgreSQL
- SQL
- HTML, CSS et JavaScript

## Installation et lancement

**1. Cloner le projet et accéder au dossier :**

```bash
git clone ADRESSE_DU_DEPOT
cd chatbot
```

**2. Créer et activer l'environnement virtuel :**

```bash
python3 -m venv venv
source venv/bin/activate
```

**3. Installer les dépendances :**

```bash
pip install -r requirements.txt
```

**4. Configurer PostgreSQL :**

Créer la base de données `kit_financial_db`, exécuter le script `database/schema.sql` et renseigner les paramètres de connexion dans le fichier `.env`.

**5. Lancer l'application :**

```bash
python3 app.py
```

**6. Ouvrir le chatbot dans un navigateur :**

http://127.0.0.1:5000

## Fonctionnalités

- Consultation du nombre de contrats produits ce mois-ci.
- Consultation du nombre de nouveaux clients.
- Calcul du montant total des primes.
- Identification des contrats arrivant à expiration.
- Répartition des contrats par statut.

## Auteur

Projet académique réalisé dans le cadre d'un stage en informatique, avec une orientation Data Science.