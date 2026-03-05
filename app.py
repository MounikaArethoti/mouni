from flask import Flask, render_template, request, redirect, url_for
from db_config import get_connection

app = Flask(__name__)

@app.route('/')
def index():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM employees1")
    data = cursor.fetchall()
    conn.close()
    return render_template('index.html', employees=data)

@app.route('/add', methods=['GET', 'POST'])
def add():
    if request.method == 'POST':
        name = request.form['name']
        email = request.form['email']
        department = request.form['department']
        salary = request.form['salary']

        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute(
            "INSERT INTO employees1 (name, email, department, salary) VALUES (%s,%s,%s,%s)",
            (name, email, department, salary)
        )
        conn.commit()
        conn.close()
        return redirect(url_for('index'))
    return render_template('add.html')

@app.route('/edit/<int:id>', methods=['GET', 'POST'])
def edit(id):
    conn = get_connection()
    cursor = conn.cursor()

    if request.method == 'POST':
        cursor.execute(
            "UPDATE employees1 SET name=%s,email=%s,department=%s,salary=%s WHERE id=%s",
            (
                request.form['name'],
                request.form['email'],
                request.form['department'],
                request.form['salary'],
                id
            )
        )
        conn.commit()
        conn.close()
        return redirect(url_for('index'))

    cursor.execute("SELECT * FROM employees1 WHERE id=%s", (id,))
    emp = cursor.fetchone()
    conn.close()
    return render_template('edit.html', emp=emp)

@app.route('/delete/<int:id>')
def delete(id):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM employees1 WHERE id=%s", (id,))
    conn.commit()
    conn.close()
    return redirect(url_for('index'))

if __name__ == '__main__':
    app.run(debug=True)
