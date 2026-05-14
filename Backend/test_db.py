import psycopg2

try:
    conn = psycopg2.connect(
        database="ascendai_db",
        user="postgres",
        password="ascend123",
        host="localhost",
        port="5432"
    )

    print("Database Connected Successfully!")

    conn.close()

except Exception as e:
    print(e)