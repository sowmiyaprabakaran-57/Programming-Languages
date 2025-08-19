import mysql.connector

# Establish connection to the MySQL database
connection = mysql.connector.connect(
    host="localhost",    # XAMPP MySQL host
    user="root",# Default XAMPP MySQL user
    port="3309",
    password="",         # Leave blank if no password is set
    database="emp"       # Your database name
)

# Create a cursor object to interact with the database
cursor = connection.cursor()

# Function to insert values into employee_tables
def insert_employee(name,id,address,dept):
    query = "INSERT INTO emp_master (name,id,address,dept) VALUES (%s, %s, %s, %s)"
    values = (name,id,address,dept)
    cursor.execute(query, values)
    connection.commit()

# Loop to keep asking for employee input until 'quit' is entered
while True:
    name = input("Enter employee name (or type 'quit' to exit): ")
    if name.lower() == 'quit':
        break
    id = input("Enter employee ID (or type 'quit' to exit): ")
    if id.lower() == 'quit':
        break
    address = input("Enter employee address (or type 'quit' to exit): ")
    if address.lower() == 'quit':
        break
    dept = input("Enter employee dept (or type 'quit' to exit): ")
    if dept.lower() == 'quit':
        break
    
    # Insert the user's input into the table
    insert_employee(name, int(id), address, dept)
    print(f"Record for {name} inserted successfully!")
    # Fetch and display all records in the table to verify the insertion
    cursor.execute("SELECT * FROM emp_master")
    rows = cursor.fetchall()
    # Display the rows
    print("\nAll records in the table:")
    for row in rows:
        print(row)

# Close the cursor and connection
cursor.close()
connection.close()
