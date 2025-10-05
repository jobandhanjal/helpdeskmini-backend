import pymysql

conn = pymysql.connect(
    host="localhost",
    user="helpdesk_user",
    password="password123",
    database="helpdesk"
)

cursor = conn.cursor()
cursor.execute("SELECT VERSION();")
print("MySQL Version:", cursor.fetchone())
conn.close()
