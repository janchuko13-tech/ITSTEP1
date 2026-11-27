import sqlite3

connection = sqlite3.connect("FruitBasket.db")
cursor = connection.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS Fruits (
    ID INTEGER PRIMARY KEY AUTOINCREMENT,
    Name TEXT,
    Color TEXT
)
""")

cursor.execute("INSERT INTO Fruits (Name, Color) VALUES ('Яблуко', 'Червоне')")
cursor.execute("INSERT INTO Fruits (Name, Color) VALUES ('Банан', 'Жовтий')")
cursor.execute("INSERT INTO Fruits (Name, Color) VALUES ('Апельсин', 'Помаранчевий')")

cursor.execute("UPDATE Fruits SET Color = 'Зелене' WHERE Name = 'Яблуко'")

cursor.execute("SELECT * FROM Fruits WHERE Color = 'Жовтий'")
print("Жовті фрукти:")
print(cursor.fetchall())

cursor.execute("SELECT * FROM Fruits")
print("Всі фрукти:")
print(cursor.fetchall())

connection.commit()
connection.close()
