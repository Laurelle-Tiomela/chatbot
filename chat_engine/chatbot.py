
import re
import unicodedata

from database.connexion import get_connection



def normalize_question(question):
    """
    Met la question en minuscules,
    supprime les accents et les caractères inutiles.
    """

    question = question.lower()

    question = unicodedata.normalize("NFD", question)

    question = "".join(
        caractere for caractere in question
        if unicodedata.category(caractere) != "Mn"
    )

    question = re.sub(r"[^\w\s]", " ", question)

    question = " ".join(question.split())

    return question



def execute_query(query, fetch_all=False):

    connection = get_connection()

    try:
        with connection.cursor() as cursor:

            cursor.execute(query)

            if fetch_all:
                return cursor.fetchall()

            return cursor.fetchone()

    finally:
        connection.close()



def get_contracts_this_month():

    query = """
        SELECT COUNT(*)
        FROM contrats
        WHERE date_souscription >= DATE_TRUNC('month', CURRENT_DATE)
        AND date_souscription < DATE_TRUNC('month', CURRENT_DATE)
            + INTERVAL '1 month';
    """

    result = execute_query(query)

    return result[0]


def get_new_clients():

    query = """
        SELECT COUNT(*)
        FROM clients
        WHERE date_creation >= DATE_TRUNC('month', CURRENT_DATE)
        AND date_creation < DATE_TRUNC('month', CURRENT_DATE)
            + INTERVAL '1 month';
    """

    result = execute_query(query)

    return result[0]


def get_total_premiums():

    query = """
        SELECT COALESCE(SUM(prime), 0)
        FROM contrats;
    """

    result = execute_query(query)

    return result[0]


def get_expiring_contracts():

    query = """
        SELECT COUNT(*)
        FROM contrats
        WHERE date_expiration BETWEEN CURRENT_DATE
        AND CURRENT_DATE + INTERVAL '30 days'
        AND statut = 'En cours';
    """

    result = execute_query(query)

    return result[0]


def get_contracts_by_status():

    query = """
        SELECT statut, COUNT(*)
        FROM contrats
        GROUP BY statut
        ORDER BY statut;
    """

    results = execute_query(query, fetch_all=True)

    return [
        {"statut": row[0], "nombre": row[1]}
        for row in results
    ]



def process_question(question):

    question = normalize_question(question)

   

    if any(mot in question for mot in [
        "expire",
        "expirent",
        "expirer",
        "expirant",
        "expiration",
        "bientot",
        "echeance"
    ]):

        nombre = get_expiring_contracts()

        return (
            f"Il y a {nombre} contrat(s) en cours "
            "qui expirent dans les 30 prochains jours."
        )


   

    elif "contrat" in question and any(mot in question for mot in [
        "mois",
        "mensuel",
        "produit",
        "produits"
    ]):

        nombre = get_contracts_this_month()

        return (
            f"Ce mois-ci, {nombre} contrat(s) "
            "ont été produits."
        )


   

    elif any(mot in question for mot in [
        "client",
        "clients"
    ]) and any(mot in question for mot in [
        "nouveau",
        "nouveaux",
        "nouvelle",
        "nouvelles"
    ]):

        nombre = get_new_clients()

        return (
            f"Nous avons enregistré {nombre} nouveau(x) "
            "client(s) ce mois-ci."
        )


   
    elif any(mot in question for mot in [
        "prime",
        "primes"
    ]):

        montant = get_total_premiums()

        montant_formate = (
            f"{montant:,.2f}".replace(",", " ").replace(".", ",")
        )

        return (
            f"Le montant total des primes enregistrées "
            f"est de {montant_formate} FCFA."
        )


   

    elif any(mot in question for mot in [
        "statut",
        "statuts",
        "repartition"
    ]):

        resultats = get_contracts_by_status()

        if not resultats:

            return "Aucun contrat n'est enregistré."

        reponses = [
            f"{ligne['statut']} : {ligne['nombre']}"
            for ligne in resultats
        ]

        return (
            "Voici la répartition des contrats : "
            + " ; ".join(reponses)
            + "."
        )


   

    else:

        return (
            "Désolé, je n'ai pas compris votre question. "
            "Vous pouvez demander des informations sur "
            "les contrats, les clients, les primes ou les statuts."
        )



if __name__ == "__main__":

    print("===== TEST DU CHATBOT ANALYTIQUE =====")

    questions = [
        "Combien de contrats ont été produits ce mois-ci ?",
        "Combien avons-nous de nouveaux clients ?",
        "Quel est le montant total des primes ?",
        "Quels contrats expirent bientôt ?",
        "Quelle est la répartition des contrats par statut ?"
    ]

    for question in questions:

        print("\nQuestion :", question)

        reponse = process_question(question)

        print("Chatbot :", reponse)
