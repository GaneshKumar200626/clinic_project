import oracledb

connection = oracledb.connect(
    user="clinic",
    password="Clinic123",
    dsn="localhost:1521/FREEPDB1"
)

cursor = connection.cursor()
cursor.execute("SELECT 'Python is connected to Oracle' FROM dual")
print(cursor.fetchone()[0])

cursor.close()
connection.close()