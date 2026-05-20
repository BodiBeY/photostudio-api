from flask import Flask, jsonify
import psycopg2

app = Flask(__name__)


def get_db_connection():
    conn = psycopg2.connect(
        host='localhost',
        port='2233',
        database='postgres',
        user='postgres',
        password='gyjjyg06'
    )
    return conn

@app.route('/photographers', methods=['GET'])
def get_photographers():
    conn = get_db_connection()
    cur = conn.cursor()
    cur.execute("SELECT * FROM photographers;")

    columns = [desc[0] for desc in cur.description]
    results = [dict(zip(columns, row)) for row in cur.fetchall()]
    cur.close()
    conn.close()
    return jsonify(results)

if __name__ == '__main__':
    app.run(debug=True)