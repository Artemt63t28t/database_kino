from flask import Flask, render_template, request, redirect
import psycopg2
import psycopg2.extras

app = Flask(__name__)

def get_db():
    conn = psycopg2.connect(
        host="localhost",
        database="kino",
        user="postgres",
        password="postgres" 
    )
    return conn

@app.route('/')
def index():
 
    conn = get_db()
    cur = conn.cursor(cursor_factory=psycopg2.extras.DictCursor)
    
    cur.execute("SELECT * FROM kino ORDER BY id_kino LIMIT 50")
    films = cur.fetchall()
    
    cur.close()
    conn.close()
    
    return render_template('index.html', films=films)

@app.route('/add', methods=['GET', 'POST'])
def add_film():
 
    if request.method == 'POST':

        name = request.form['name']
        film_type = request.form['type']
        genre = request.form['genre']
        country = request.form['country']
        year = request.form['year']

        conn = get_db()
        cur = conn.cursor()
        
        query = """
        INSERT INTO kino (name_kino, type, genre, country_of_production, year_of_release)
        VALUES (%s, %s, %s, %s, %s)
        """
        
        cur.execute(query, (name, film_type, genre, country, year))
        conn.commit()
        
        cur.close()
        conn.close()
        
        return redirect('/')
    
    return render_template('add.html')

@app.route('/edit/<int:id>', methods=['GET', 'POST'])
def edit_film(id):
    """Редактирование фильма (UPDATE)"""
    conn = get_db()
    cur = conn.cursor(cursor_factory=psycopg2.extras.DictCursor)
    
    if request.method == 'POST':
        name = request.form['name']
        film_type = request.form['type']
        genre = request.form['genre']
        country = request.form['country']
        year = request.form['year']
        
        query = """
        UPDATE kino 
        SET name_kino = %s, type = %s, genre = %s, 
            country_of_production = %s, year_of_release = %s
        WHERE id_kino = %s
        """
        
        cur.execute(query, (name, film_type, genre, country, year, id))
        conn.commit()
        
        cur.close()
        conn.close()
        
        return redirect('/')
    
    cur.execute("SELECT * FROM kino WHERE id_kino = %s", (id,))
    film = cur.fetchone()
    
    cur.close()
    conn.close()
    
    return render_template('edit.html', film=film)

@app.route('/delete/<int:id>')
def delete_film(id):
    """Удаление фильма (DELETE)"""
    conn = get_db()
    cur = conn.cursor()
    
    cur.execute("DELETE FROM kino WHERE id_kino = %s", (id,))
    conn.commit()
    
    cur.close()
    conn.close()
    
    return redirect('/')

if __name__ == '__main__':
    app.run(debug=True, port=5000)
