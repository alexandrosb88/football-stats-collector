
import sqlite3

DB_NAME = "football.db"

conn = sqlite3.connect(DB_NAME)
cursor = conn.cursor()

# Enable foreign key checking for this connection
cursor.execute("PRAGMA foreign_keys = ON")

# Get all tables
cursor.execute("""
    SELECT name, sql
    FROM sqlite_master
    WHERE type = 'table'
    AND name NOT LIKE 'sqlite_%'
    ORDER BY name
""")

tables = cursor.fetchall()

for table_name, schema in tables:

    print("\n" + "=" * 80)
    print(f"TABLE: {table_name}")
    print("=" * 80)

    # Table creation SQL
    print("\nSCHEMA:")
    print(schema)

    # Columns
    print("\nCOLUMNS:")
    cursor.execute(f"PRAGMA table_info('{table_name}')")

    for column in cursor.fetchall():
        cid, name, data_type, not_null, default, pk = column
        print(
            f"Name: {name} | "
            f"Type: {data_type} | "
            f"Not Null: {not_null} | "
            f"Primary Key: {pk} | "
            f"Default: {default}"
        )

    # Foreign keys
    print("\nFOREIGN KEYS:")
    cursor.execute(f"PRAGMA foreign_key_list('{table_name}')")

    foreign_keys = cursor.fetchall()

    if foreign_keys:
        for fk in foreign_keys:
            print(fk)
    else:
        print("No foreign keys")

    # Indexes
    print("\nINDEXES:")
    cursor.execute(f"PRAGMA index_list('{table_name}')")

    indexes = cursor.fetchall()

    if indexes:
        for index in indexes:
            print(index)
    else:
        print("No indexes")

conn.close()
