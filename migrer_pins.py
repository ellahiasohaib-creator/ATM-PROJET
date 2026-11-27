from database import get_connection
from security import hasher_pin

conn = get_connection()
cursor = conn.cursor()

cursor.execute("SELECT id, pin FROM carte")
cartes = cursor.fetchall()

for carte_id, pin in cartes:
    if "$" in pin:
        continue
    cursor.execute(
        "UPDATE carte SET pin = %s WHERE id = %s",
        (hasher_pin(pin), carte_id)
    )

conn.commit()
cursor.close()
conn.close()
print("PINs hashés avec succès.")