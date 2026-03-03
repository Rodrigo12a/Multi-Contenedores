import mysql.connector
import redis
import time

# Esperar a que MySQL esté listo
time.sleep(10)

print("Conectando a MySQL...")

db = mysql.connector.connect(
    host="mysql",
    user="root",
    password="root",
    database="prueba"
)

cursor = db.cursor()
cursor.execute("CREATE TABLE IF NOT EXISTS test (id INT AUTO_INCREMENT PRIMARY KEY, name VARCHAR(255))")
cursor.execute("INSERT INTO test (name) VALUES ('Rodrigo')")
db.commit()

print("Datos insertados en MySQL")

print("Conectando a Redis...")

r = redis.Redis(host="redis", port=6379)
r.set("mensaje", "Hola desde Python 🚀")

print("Datos guardados en Redis")