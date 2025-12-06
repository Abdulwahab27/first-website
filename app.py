# print("FILE IS RUNNING")

# from flask import Flask
# import pymysql     
# app = Flask(__name__)

# print("a")

# db = pymysql.connect(
#     host="localhost",
#     user="root",
#     password="Abdulwahab@212007",
#     database="userdb"
# )

# print("b")

# @app.route('/')
# def index():
#     return "Hello, World!"

# @app.route('/users')
# def users():
#     cursor = db.cursor()
#     cursor.execute("SELECT * FROM users")
#     users = cursor.fetchall()
#     cursor.close()
#     return str(users)


# if __name__ == "__main__":
#     app.run(debug=True)






















from flask import Flask, request, render_template
import pymysql

app = Flask(__name__)

# Connect to the database
db = pymysql.connect(
    host="localhost",
    user="root",
    password="Abdulwahab@212007",
    database="userdb"
)

@app.route('/')
def index():
    # You can serve your book.html file
    return render_template('book.html')

@app.route('/book', methods=['POST'])
def book():
    # Get form data
    full_name = request.form.get('Full Name')
    email = request.form.get('Email')
    service = request.form.get('service')
    barber = request.form.get('barber')
    pay = request.form.get('pay')
    time = request.form.get('time')
    date = request.form.get('date')

    # Insert into database
    cursor = db.cursor()
    sql = "INSERT INTO users (full_name, email, service, barber, pay, time, date) VALUES (%s, %s, %s, %s, %s, %s, %s)"
    cursor.execute(sql, (full_name, email, service, barber, pay, time, date))
    db.commit()
    cursor.close()

    return "Booking Successful!"
    
if __name__ == "__main__":
    app.run(debug=True)




































# print("FILE IS RUNNING")
# from flask import Flask
# import mysql.connector

# app = Flask(__name__)
# print("a")

# # Fixed connection
# db = mysql.connector.connect(
#     host="127.0.0.1",
#     user="root",
#     password="Abdulwahab@212007",
#     database="userdb",
#     connection_timeout=5
# )

# print("b")  # Should now print

# @app.route('/')
# def index():
#     return "Hello, World!"

# @app.route('/users')
# def users():
#     cursor = db.cursor()
#     cursor.execute("SELECT * FROM user")  # use the correct table name
#     users = cursor.fetchall()
#     cursor.close()
#     return str(users)

# if __name__ == "__main__":
#     app.run(debug=True)










































# from flask import Flask, render_template, request, redirect
# import sqlite3

# app = Flask(__name__)
# app.secret_key = "supersecretkey"  # Needed for sessions

# # Database connection helper
# def get_db():
#     conn = sqlite3.connect("my_database.db")
#     conn.row_factory = sqlite3.Row
#     return conn

# #//try:
# #//except as E:
# #//finally


# # ----------------------------
# # ROUTES FOR STATIC PAGES
# # ----------------------------

# @app.route("/")
# def index():
#     return render_template("index.html")

# @app.route("/price")
# def price():
#     return render_template("price.html")

# @app.route("/service")
# def service():
#     return render_template("service.html")

# @app.route("/team")
# def team():
#     return render_template("team.html")



# # ----------------------------
# # USER REGISTRATION
# # ----------------------------

# @app.route("/submit", methods=["POST"])
# def submit():
#     name = request.form["name"]
#     return f"Hello, {name}!"

# @app.route("/CreateAccount", methods=["GET", "POST"])
# def create_account():
#     if request.method == "POST":
#         name = request.form["name"]
#         surname = request.form["surname"]
#         dob = request.form["dob"]
#         telephone = request.form["telephone"]
#         email = request.form["email"]
#         password = request.form["password"]

#         conn = None 
#         try:
#          # Save to database
#          conn = get_db()
#          cur = conn.cursor()
#          cur.execute(
#             "INSERT INTO users (name, surname, dob, telephone, email, password) VALUES (?, ?, ?, ?, ?, ?)",
#             (name, surname, dob, telephone, email, password),
#          )
#         conn.commit()
#         conn.close()

#         return "Registration successful!"

#     return render_template("CreateAccount.html")


# # ----------------------------
# # RUN APP
# # ----------------------------
# if __name__ == "__main__":
#     app.run(debug=True)
