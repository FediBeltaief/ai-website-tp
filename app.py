import mysql.connector
from flask import Flask, request, render_template
app= Flask(__name__)
def get_db_connection():
	connection=mysql.connector.connect(
		host='localhost',
		user='root',
		password='',
		database='rendez_vous')
	return connection
@app.route('/')
def index():
	return render_template('index.html')

@app.route('/prender_rdv', methods=['POST'])
def prender_rdv():
	nom =request.form['nom']
	email = request.form['email']
	date = request.form['date']
	heure = request.form['heure']
	motif = request.form['motif']
	
	connection = get_db_connection()
	cursor = connection.cursor()
	cursor.execute(
		"INSERT INTO rdv (nom, email, date, heure, motif) VALUES (%s, %s, %s, %s, %s)",
		(nom,email, date, heure,motif))				
	connection.commit()
	cursor.close()
	connection.close()
	return "Rendez-vous pris avec succés ! "
if __name__ == '__main__':
	app.run(debug=True)
