from flask import Flask, render_template, request, redirect
import sqlite3

app = Flask(__name__)

def init_db():
    conn = sqlite3.connect('database.db')
    conn.execute('''
        CREATE TABLE IF NOT EXISTS employees (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT,
            salary REAL
        )
    ''')
    conn.close()

@app.route('/')
def index():
    conn = sqlite3.connect('database.db')
    employees = conn.execute('SELECT * FROM employees').fetchall()

    # Calculate stats
    total_employees = len(employees)
    total_salary = sum([emp[2] for emp in employees]) if employees else 0
    avg_salary = total_salary / total_employees if total_employees > 0 else 0

    conn.close()

    return render_template(
        'index.html',
        employees=employees,
        total_employees=total_employees,
        total_salary=total_salary,
        avg_salary=round(avg_salary, 2)
    )

@app.route('/add', methods=['POST'])
def add():
    name = request.form['name']
    salary = request.form['salary']

    conn = sqlite3.connect('database.db')
    conn.execute('INSERT INTO employees (name, salary) VALUES (?, ?)', (name, salary))
    conn.commit()
    conn.close()

    return redirect('/')

@app.route('/delete/<int:id>')
def delete(id):
    conn = sqlite3.connect('database.db')
    conn.execute('DELETE FROM employees WHERE id=?', (id,))
    conn.commit()
    conn.close()
    return redirect('/')

if __name__ == '__main__':
    init_db()
    app.run(debug=True)