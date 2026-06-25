# import sqlite3
# # Connect to a database (creates a new one if it doesnt exist)
# conn = sqlite3.connect('myydatabase.db')

# cursor = conn.cursor()

# cursor.execute(''' 
#     CREATE TABLE IF NOT EXISTS user
#     (id INTEGER PRIMARY KEY,
#     username TEXT NOT NULL, 
#     age INTEGER,
#     email TEXT UNIQUE)
#     ''')

# conn.commit()




# import sqlite3
# # Connect to a database (creates a new one if it doesnt exist)
# conn = sqlite3.connect('myydatabase.db')

# cursor = conn.cursor()

# cursor.execute("INSERT INTO user (username, age, email) VALUES ('Alice', 30, 'alice@example.com')")

# conn.commit()




# import sqlite3
# # Connect to a database (creates a new one if it doesnt exist)
# conn = sqlite3.connect('myydatabase.db')

# cursor = conn.cursor()

# user = [
#     ('Bob', 25, 'bob@example.com'),
#     ('charlie', 35, 'charlie@example.com')
# ]
# cursor.executemany("INSERT INTO user (username, age, email) VALUES (?,?,?)", user)

# conn.commit()





# import sqlite3
# # Connect to a database (creates a new one if it doesnt exist)
# conn = sqlite3.connect('myydatabase.db')

# cursor = conn.cursor()

# cursor.execute("SELECT * FROM user")
# rows=cursor.fetchall()
# for row in rows:
#     print(row)
    
# cursor.execute("SELECT * FROM user where age>30")
# filtered_rows = cursor.fetchall()
# for row in filtered_rows:

#     print(row)




# import sqlite3
# # Connect to a database (creates a new one if it doesnt exist)
# conn = sqlite3.connect('myydatabase.db')

# cursor = conn.cursor()

# cursor.execute("SELECT * FROM user")
# rows=cursor.fetchall()
# for row in rows:
#     print(row)
    
# cursor.execute("SELECT * FROM user WHERE age>30")
# filtered_rows = cursor.fetchall()
# for row in filtered_rows:

#     print(row)




# import sqlite3
# # Connect to a database (creates a new one if it doesnt exist)
# conn = sqlite3.connect('myydatabase.db')

# cursor = conn.cursor()

# cursor.execute("UPDATE user SET age = 31 WHERE username = 'alice'")

# conn.commit()




# import sqlite3
# # Connect to a database (creates a new one if it doesnt exist)
# conn = sqlite3.connect('myydatabase.db')

# cursor = conn.cursor()

# cursor.execute("DELETE FROM user WHERE username = 'Bob'")

# conn.commit()


# cursor.close()
# conn.close()#execute the program



vncjdknsz

mxklM
cnklz
jcxopz
j
xz