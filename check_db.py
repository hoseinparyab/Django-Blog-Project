import MySQLdb

try:
    # Connect without selecting a database to list them
    db = MySQLdb.connect(host="localhost", user="root", passwd="", port=3306)
    cursor = db.cursor()
    cursor.execute("SHOW DATABASES;")
    databases = [x[0] for x in cursor.fetchall()]
    print("Connected successfully.")
    print("Available databases:")
    for d in databases:
        print(f"- {d}")
        
    if 'django_blog_db' in databases:
        print("\nSUCCESS: 'django_blog_db' exists.")
    else:
        print("\nFAILURE: 'django_blog_db' does NOT exist.")
        
except Exception as e:
    print(f"Connection failed: {e}")
