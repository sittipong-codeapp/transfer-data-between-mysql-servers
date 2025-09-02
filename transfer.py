import mysql.connector
import time

time.sleep(10)

source_config = {
    'host': 'localhost',
    'port': 3306,
    'user': 'root',
    'password': 'root',
    'database': 'sourcedb'
}

target_config = {
    'host': 'localhost',
    'port': 3307,
    'user': 'root',
    'password': 'root',
    'database': 'targetdb'
}

source_conn = mysql.connector.connect(**source_config)
target_conn = mysql.connector.connect(**target_config)

source_cursor = source_conn.cursor()
target_cursor = target_conn.cursor()

source_cursor.execute("SELECT * FROM users")
rows = source_cursor.fetchall()

batch_size = 100
total_rows = 0

for i in range(0, len(rows), batch_size):
    batch = rows[i:i + batch_size]
    if batch:
        query = "INSERT INTO users (id, name, email) VALUES " + ",".join(["(%s, %s, %s)"] * len(batch))
        flat_data = [item for row in batch for item in row]
        target_cursor.execute(query, flat_data)
        total_rows += len(batch)

target_conn.commit()

print(f"Transferred {total_rows} rows")

source_conn.close()
target_conn.close()
