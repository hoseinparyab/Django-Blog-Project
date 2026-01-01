import MySQLdb

try:
    db = MySQLdb.connect(host="localhost", user="root", passwd="", port=3306)
    cursor = db.cursor()
    try:
        cursor.execute("CREATE DATABASE django_blog_db CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;")
        print("Database 'django_blog_db' created successfully.")
    except MySQLdb.ProgrammingError as e:
        if e.args[0] == 1007: # Database exists
            print("Database 'django_blog_db' already exists.")
        else:
            raise e
except Exception as e:
    print(f"Error: {e}")
