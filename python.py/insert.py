import mysql.connector

# Establish connection to the MySQL database
connection = mysql.connector.connect(
    host="localhost",    # XAMPP MySQL host
    user="root",# Default XAMPP MySQL user
    port="3309",
    password="",         # Leave blank if no password is set
    database="emp"       # Your database name
)
if connection.is_connected():
    print("Successfully connected to the database")
    cursor = connection.cursor()
    cursor.execute("SELECT DATABASE()")
    db=cursor.fetchone()
    print("You're connected to database:",db)
    sql = "INSERT INTO emp_master(name,id,address,dept) VALUES(%s,%s,%s,%s)"
    values=("kamu",567,"delhi","cse")
    cursor.execute(sql,values)
    connection.commit()
    print("Record deleted successfully")
    cursor.close()
    connection.close()
    
