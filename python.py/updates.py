import mysql.connector

# Establish connection to the MySQL database
connection = mysql.connector.connect(
    host="localhost",    # XAMPP MySQL host
    user="root",         # Default XAMPP MySQL user
    port="3309",         # Check if this is the correct port
    password="",         # Leave blank if no password is set
    database="emp"       # Your database name
)

if connection.is_connected():
    print("Successfully connected to the database")
    cursor = connection.cursor()
    cursor.execute("SELECT DATABASE()")
    db = cursor.fetchone()
    print("You're connected to database:", db)

    # Correct SQL for updating a record
    sql = "UPDATE emp_master SET name = %s, dept = %s WHERE id = %s"
    values = ("thaara", "aiml&cse", 657)  # Include the ID in the values

    # Execute the update
    cursor.execute(sql, values)
    connection.commit()

    print("Record updated successfully")

# Close the cursor and connection
cursor.close()
connection.close()
