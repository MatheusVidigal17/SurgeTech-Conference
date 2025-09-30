import sqlite3

# Conectar ao banco de dados
conn = sqlite3.connect("surgetech_conference.db")
cursor = conn.cursor()

# Consulta de exemplo: listar todas as tabelas do banco
cursor.execute("SELECT name FROM sqlite_master WHERE type='table';")
tables = cursor.fetchall()

print("Tabelas no banco de dados:")
for table in tables:
    print("-", table[0])

conn.close()
