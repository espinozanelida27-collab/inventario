import sqlite3

def get_db_connection():
    conn = sqlite3.connect('inventario.db')
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    conn = get_db_connection()
    cursor = conn.cursor()
    
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS productos (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nombre TEXT NOT NULL,
            categoria TEXT NOT NULL,
            precio REAL NOT NULL,
            stock INTEGER NOT NULL
        )
    ''')
    
    # Insertar datos de ejemplo
    cursor.execute('SELECT COUNT(*) FROM productos')
    if cursor.fetchone()[0] == 0:
        productos_ejemplo = [
            ('Laptop HP Pavilion', 'Computadoras', 899.99, 12),
            ('Mouse Genius', 'Periféricos', 19.99, 50),
            ('Teclado Logitech K120', 'Periféricos', 29.99, 30),
            ('Monitor LG 22"', 'Monitores', 159.99, 10),
            ('SSD Kingston 500GB', 'Almacenamiento', 59.99, 25)
        ]
        cursor.executemany('''
            INSERT INTO productos (nombre, categoria, precio, stock)
            VALUES (?, ?, ?, ?)
        ''', productos_ejemplo)
    
    conn.commit()
    conn.close()
    print("Base de datos creada exitosamente")

if __name__ == '__main__':
    init_db()