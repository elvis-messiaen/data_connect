from db_connection import get_connection


def fetch_data():
    conn = None
    cursor = None
    try:
        conn = get_connection()

        cursor = conn.cursor()

        # 1. Récupérer une seule ligne par ID
        cursor.execute("SELECT * FROM data_extract_colonne_e WHERE id = %s", (8,))
        ligne = cursor.fetchone()
        print("fetchone :", ligne)

        # 2. Récupérer toutes les lignes
        cursor.execute("SELECT * FROM data_extract_colonne_e")
        toutes = cursor.fetchall()
        print("fetchall :", toutes)

        # 3. Récupérer avec une condition
        cursor.execute("SELECT * FROM data_extract_colonne_e WHERE numero_client > %s", (1005,))
        filtre = cursor.fetchall()
        print("fetchall filtré :", filtre)

    except Exception as e:
        print("Erreur :", e)
    finally:
        if cursor:
            cursor.close()
        if conn:
            conn.close()

fetch_data()
