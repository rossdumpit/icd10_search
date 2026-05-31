import psycopg2


conn =  psycopg2.connect(
    dbname = "traumaicd",
    user = "your_username",
    password = "your_password",
    host = "localhost"
)

cursor = conn.cursor()