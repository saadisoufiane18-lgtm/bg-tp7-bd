# TP7 - Exercice 16 : mini application CRUD (Flask + MySQL)
# outils de Flask (vu dans le slide 98, ch.6 Flask)
from flask import Flask, render_template, request, redirect

# Step_1 : importer le connecteur Flask_MySQL (vu dans le slide 98, ch.7 Base de données)
from flaskext.mysql import MySQL

app = Flask(__name__)  # création de l'application (vu dans le slide 101, ch.6 Flask)

# Step_2 : créer l'objet MySQL (vu dans le slide 99, ch.7 Base de données)
mysql = MySQL()

# Step_4 : paramètres de connexion à la base (vu dans le slide 101, ch.7 Base de données)
app.config['MYSQL_DATABASE_USER'] = 'root'
app.config['MYSQL_DATABASE_PASSWORD'] = 'pass_root'
app.config['MYSQL_DATABASE_DB'] = 'db_persons'
app.config['MYSQL_DATABASE_HOST'] = 'localhost'
app.config['MYSQL_DATABASE_PORT'] = 3306

# Step_3 : associer MySQL à l'application (vu dans le slide 100, ch.7 Base de données)
mysql.init_app(app)

# garder l'ordre des clés dans le JSON affiché par le filtre tojson
app.jinja_env.policies["json.dumps_kwargs"] = {"sort_keys": False}


# exécute une requête qui modifie la table (fonction, vu dans le slide 108, ch.7 Base de données)
def execute_query(query, values):
    conn = mysql.connect()      # connexion (vu dans le slide 103, ch.7 Base de données)
    cursor = conn.cursor()
    cursor.execute(query, values)
    conn.commit()               # valider la modification (vu dans le slide 108, ch.7 Base de données)
    cursor.close()
    conn.close()


# lit toutes les personnes de la table (SELECT, vu dans le slide 103, ch.7 Base de données)
def get_persons():
    conn = mysql.connect()
    cursor = conn.cursor()
    cursor.execute("SELECT id, nom, prenom, points FROM person ORDER BY id")
    data = cursor.fetchall()
    cursor.close()
    conn.close()
    return data


def total_points(data):
    total = 0
    for row in data:  # boucle for (vu dans le slide 38, ch.6 Flask)
        total += row[3]
    return total


@app.route('/')
def index():
    data = get_persons()
    return render_template('index.html', data=data,
                           lignes=len(data), points=total_points(data))


# ---------- Ajouter ----------
@app.route('/formAdd')
def formAdd():
    return render_template('formAdd.html')


@app.route('/addPerson', methods=["POST"])
def addPerson():
    # données du formulaire (vu dans le slide 108, ch.7 Base de données)
    nom = request.form['nom']
    prenom = request.form['prenom']
    points = request.form['points']

    # calcul du nouvel id
    conn = mysql.connect()
    cursor = conn.cursor()
    cursor.execute("SELECT max(id) FROM person")
    max_ID = cursor.fetchall()[0][0]
    cursor.close()
    conn.close()
    if max_ID is None:  # la table est vide
        max_ID = 0

    # requête paramétrée avec %s (vu dans le slide 108, ch.7 Base de données)
    execute_query("INSERT INTO person VALUES (%s, %s, %s, %s)",
                  (max_ID + 1, nom, prenom, points))
    return redirect('/')


# ---------- Modifier ----------
@app.route('/formUpdate')
def formUpdate():
    return render_template('formUpdate.html')


@app.route('/updatePerson', methods=["POST"])
def updatePerson():
    id = request.form['id']
    nom = request.form['nom']
    prenom = request.form['prenom']
    points = request.form['points']
    execute_query("UPDATE person SET nom=%s, prenom=%s, points=%s WHERE id=%s",
                  (nom, prenom, points, id))
    return redirect('/')


# ---------- Supprimer ----------
@app.route('/formDelete')
def formDelete():
    return render_template('formDelete.html')


@app.route('/deletePerson', methods=["POST"])
def deletePerson():
    id = request.form['id']
    execute_query("DELETE FROM person WHERE id=%s", (id,))
    return redirect('/')


# ---------- JSON ----------
@app.route('/dataJson')
def dataJson():
    rows = get_persons()
    persons = []
    for row in rows:
        persons.append({"nom": row[1], "prenom": row[2], "points": row[3]})

    data = {"data": persons, "lignes": len(rows), "points": total_points(rows)}
    return render_template('dataJson.html', data=data)


# lancement du serveur sur le port 5000 (vu dans le slide 91, ch.6 Flask)
if __name__ == '__main__':
    app.run(port=5000, debug=True)
