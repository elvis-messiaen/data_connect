# Connexion PostgreSQL avec Python

## Prérequis

- Python 3.12+
- PostgreSQL 18 — [postgresql.org/download](https://www.postgresql.org/download/)
- DBeaver — [dbeaver.io](https://dbeaver.io/)
- Packages : `psycopg2-binary`, `python-dotenv`

```bash
pip install -r requirements.txt
```

---

## 1. Démarrer PostgreSQL

**macOS (Homebrew) :**
```bash
brew services start postgresql@18
```

**Windows :**
Via le panneau des services Windows (`services.msc`) → démarrer `postgresql-x64-18`.

**Linux :**
```bash
sudo systemctl start postgresql
```

---

## 2. Créer la connexion dans DBeaver

1. Ouvrir DBeaver → `Nouvelle connexion` → choisir **PostgreSQL**
2. Remplir les champs :
   - **Host** : `localhost`
   - **Port** : `5432`
   - **Database** : `postgres`
   - **Username** : `postgres` (Windows/Linux) ou ton nom d'utilisateur système (macOS avec Homebrew)
   - **Password** : vide
3. Cliquer **Tester la connexion** puis valider

> Dans les paramètres de connexion, activer **"Show all databases"** pour pouvoir créer une BDD.

---

## 3. Créer la base de données

Dans le panneau gauche de DBeaver :
- Clic droit sur `Databases` → `Create Database`
- Nom : `data_connect`
- Template : `template1`
- Valider

---

## 4. Créer la table

Ouvrir un éditeur SQL dans DBeaver et exécuter :

```sql
CREATE TABLE data_extract_colonne_e (
    id               SERIAL PRIMARY KEY,
    nom_colonne      VARCHAR(255),
    nom_client       VARCHAR(255),
    numero_client    INTEGER
);
```

---

## 5. Insérer des données

```sql
INSERT INTO data_extract_colonne_e (nom_colonne, nom_client, numero_client) VALUES
    ('Colonne A', 'Alice Dupont',    1001),
    ('Colonne B', 'Bob Martin',      1002),
    ('Colonne C', 'Claire Bernard',  1003),
    ('Colonne D', 'David Leroy',     1004),
    ('Colonne E', NULL,              1005),
    ('Colonne F', 'Fatima Diallo',   1006),
    (NULL,        'Georges Petit',   1007),
    ('Colonne H', 'Hugo Moreau',     NULL),
    ('Colonne I', NULL,              1009),
    ('Colonne J', 'Julie Simon',     1010);
```

---

## 6. Configurer le fichier .env

Créer un fichier `.env` à la racine du projet :

```
DB_HOST=localhost
DB_PORT=5432
DB_NAME=data_connect
DB_USER=ton_username
DB_PASSWORD=
```

> Ne jamais commit le fichier `.env` — ajouter `.env` dans `.gitignore`.

---

## 7. Connexion depuis Python

`db_connection.py` expose une fonction `get_connection()` qui lit les variables du `.env` :

```python
from db_connection import get_connection

conn = get_connection()
```

---

## 8. Récupérer des données

| Méthode | Description | Retourne |
|---|---|---|
| `fetchone()` | Une seule ligne | tuple |
| `fetchall()` | Toutes les lignes | liste de tuples |
| `fetchall()` + `WHERE` | Lignes filtrées | liste de tuples |

Toujours entourer les requêtes d'un `try / except / finally` pour fermer proprement le curseur et la connexion.
