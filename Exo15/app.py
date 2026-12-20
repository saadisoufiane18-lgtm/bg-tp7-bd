# TP7 - Exercice 15 : sélection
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


# page d'accueil : lecture de la table person (SELECT, vu dans le slide 103, ch.7 Base de données)
@app.route('/')
def index():
    conn = mysql.connect()      # connexion (vu dans le slide 103, ch.7 Base de données)
    cursor = conn.cursor()      # curseur pour exécuter les requêtes
    cursor.execute("SELECT * FROM person")
    data = cursor.fetchall()    # toutes les lignes (vu dans le slide 103, ch.7 Base de données)
    cursor.close()
    conn.close()
    # la variable data est envoyée au template (vu dans le slide 103, ch.7 Base de données)
    return render_template('index.html', data=data)

# affichage du formulaire d'insertion (route, vu dans le slide 105, ch.6 Flask)
@app.route('/formAdd')
def formAdd():
    return render_template('formAdd.html')


# insertion dans la base avec la méthode POST (vu dans le slide 108, ch.7 Base de données)
@app.route('/addPerson', methods=["POST"])
def doAddPerson():
    # récupérer les données du formulaire (vu dans le slide 108, ch.7 Base de données)
    nom = request.form['valNom']
    prenom = request.form['valPrenom']
    points = request.form['valPoints']

    conn = mysql.connect()
    cursor = conn.cursor()

    # chercher le plus grand id pour calculer le nouveau
    cursor.execute("SELECT max(id) FROM person")
    max_ID = cursor.fetchall()[0][0]
    if max_ID is None:  # la table est vide
        max_ID = 0
    new_ID = max_ID + 1

    # requête paramétrée avec %s (vu dans le slide 108, ch.7 Base de données)
    cursor.execute("INSERT INTO person VALUES (%s, %s, %s, %s)",
                   (new_ID, nom, prenom, points))
    conn.commit()  # valider la modification (vu dans le slide 108, ch.7 Base de données)
    cursor.close()
    conn.close()
    return redirect('formAdd')

# affichage du formulaire de mise à jour
@app.route('/formUpdate')
def formUpdate():
    return render_template('formUpdate.html')


# mise à jour d'une ligne avec UPDATE (vu dans le slide 46, ch.7 Base de données)
@app.route('/updatePerson', methods=["POST"])
def doUpdatePerson():
    id = request.form['valId']
    nom = request.form['valNom']
    prenom = request.form['valPrenom']
    points = request.form['valPoints']

    conn = mysql.connect()
    cursor = conn.cursor()
    cursor.execute("UPDATE person SET nom=%s, prenom=%s, points=%s WHERE id=%s",
                   (nom, prenom, points, id))
    conn.commit()
    cursor.close()
    conn.close()
    return redirect('/formUpdate')

# affichage du formulaire de suppression
@app.route('/formDelete')
def formDelete():
    return render_template('formDelete.html')


# suppression d'une ligne avec DELETE (vu dans le slide 46, ch.7 Base de données)
@app.route('/deletePerson', methods=["POST"])
def deletePerson():
    id = request.form['valId']

    conn = mysql.connect()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM person WHERE id=%s", (id,))
    conn.commit()
    cursor.close()
    conn.close()
    return redirect('/formDelete')


# lancement du serveur sur le port 5000 (vu dans le slide 91, ch.6 Flask)
if __name__ == '__main__':
    app.run(port=5000, debug=True)
