import pymysql

def connect_db():
    return pymysql.connect(
        host="localhost",
        user="root",
        password="",      
        database="news_db",
        port=3306
    )

def create_table():
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS news (
        id INT AUTO_INCREMENT PRIMARY KEY,
        title TEXT,
        content TEXT,
        date DATE,
        sentiment VARCHAR(20),
        category VARCHAR(50)
    )
    """)

    conn.commit()
    conn.close()

def insert_article(article):
    conn = connect_db()
    cursor = conn.cursor()

    sql = """
    INSERT INTO news (title, content, date, sentiment, category)
    VALUES (%s, %s, %s, %s, %s)
    """

    cursor.execute(sql, (
        article["title"],
        article["content"],
        article["date"],
        article["sentiment"],
        article["category"]
    ))

    conn.commit()
    conn.close()

def fetch_all():
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM news")
    data = cursor.fetchall()

    conn.close()
    return data

if __name__ == "__main__":
    data = fetch_all()
    print(data)