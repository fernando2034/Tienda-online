import sqlite3
import os
from datetime import datetime

# Ruta absoluta basada en la ubicación del archivo: evita errores de
# "no encuentra la base de datos" cuando Streamlit Cloud ejecuta la app
# desde un directorio de trabajo distinto.
DB_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "fashion_store.db")

def get_connection():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

def init_database():
    conn = get_connection()
    c = conn.cursor()

    c.executescript("""
        CREATE TABLE IF NOT EXISTS products (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL UNIQUE,
            description TEXT,
            price REAL NOT NULL,
            original_price REAL,
            category TEXT NOT NULL,
            subcategory TEXT,
            brand TEXT,
            sizes TEXT,
            colors TEXT,
            images TEXT,
            stock INTEGER DEFAULT 100,
            rating REAL DEFAULT 4.5,
            reviews INTEGER DEFAULT 0,
            tags TEXT,
            featured INTEGER DEFAULT 0,
            new_arrival INTEGER DEFAULT 0,
            on_sale INTEGER DEFAULT 0,
            created_at TEXT DEFAULT CURRENT_TIMESTAMP
        );

        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            email TEXT UNIQUE NOT NULL,
            password_hash TEXT NOT NULL,
            full_name TEXT,
            phone TEXT,
            address TEXT,
            city TEXT,
            country TEXT DEFAULT 'México',
            created_at TEXT DEFAULT CURRENT_TIMESTAMP
        );

        CREATE TABLE IF NOT EXISTS cart (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            session_id TEXT NOT NULL,
            product_id INTEGER NOT NULL,
            size TEXT,
            color TEXT,
            quantity INTEGER DEFAULT 1,
            added_at TEXT DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (product_id) REFERENCES products(id)
        );

        CREATE TABLE IF NOT EXISTS orders (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            order_number TEXT UNIQUE NOT NULL,
            session_id TEXT,
            user_id INTEGER,
            full_name TEXT NOT NULL,
            email TEXT NOT NULL,
            phone TEXT,
            address TEXT NOT NULL,
            city TEXT NOT NULL,
            state TEXT,
            zip_code TEXT,
            country TEXT DEFAULT 'México',
            subtotal REAL NOT NULL,
            shipping REAL DEFAULT 0,
            discount REAL DEFAULT 0,
            total REAL NOT NULL,
            payment_method TEXT DEFAULT 'card',
            payment_status TEXT DEFAULT 'pending',
            order_status TEXT DEFAULT 'processing',
            notes TEXT,
            created_at TEXT DEFAULT CURRENT_TIMESTAMP
        );

        CREATE TABLE IF NOT EXISTS order_items (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            order_id INTEGER NOT NULL,
            product_id INTEGER NOT NULL,
            product_name TEXT NOT NULL,
            size TEXT,
            color TEXT,
            quantity INTEGER NOT NULL,
            price REAL NOT NULL,
            FOREIGN KEY (order_id) REFERENCES orders(id),
            FOREIGN KEY (product_id) REFERENCES products(id)
        );

        CREATE TABLE IF NOT EXISTS wishlist (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            session_id TEXT NOT NULL,
            product_id INTEGER NOT NULL,
            added_at TEXT DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (product_id) REFERENCES products(id)
        );

        CREATE TABLE IF NOT EXISTS reviews (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            product_id INTEGER NOT NULL,
            user_name TEXT NOT NULL,
            rating INTEGER NOT NULL,
            comment TEXT,
            created_at TEXT DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (product_id) REFERENCES products(id)
        );

        CREATE TABLE IF NOT EXISTS discount_codes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            code TEXT UNIQUE NOT NULL,
            discount_type TEXT DEFAULT 'percentage',
            discount_value REAL NOT NULL,
            min_order REAL DEFAULT 0,
            uses_left INTEGER DEFAULT 100,
            expires_at TEXT,
            active INTEGER DEFAULT 1
        );
    """)

    c.execute("SELECT COUNT(*) FROM products")
    if c.fetchone()[0] == 0:
        seed_products(c)

    c.execute("SELECT COUNT(*) FROM discount_codes")
    if c.fetchone()[0] == 0:
        seed_discounts(c)

    conn.commit()
    conn.close()

def seed_products(c):
    IMG_VESTIDO_SEDA = "https://images.unsplash.com/photo-1585487000160-6ebcfceb0d03?auto=format&fit=crop&w=600&q=80"
    IMG_PANTALON_WIDELEG = "https://images.unsplash.com/photo-1506629082955-511b1aa562c8?auto=format&fit=crop&w=600&q=80"
    IMG_CAMISETA_MUJER = "https://images.unsplash.com/photo-1523381210434-271e8be1f52b?auto=format&fit=crop&w=600&q=80"
    IMG_FALDA_MIDI = "https://images.unsplash.com/photo-1572804013427-4d7ca7268217?auto=format&fit=crop&w=600&q=80"
    IMG_SLIP_DRESS = "https://images.unsplash.com/photo-1596783074918-c84cb06531ca?auto=format&fit=crop&w=600&q=80"
    IMG_CAMISA_OXFORD = "https://images.unsplash.com/photo-1596755094514-f87e34085b2c?auto=format&fit=crop&w=600&q=80"
    IMG_TRAJE = "https://images.unsplash.com/photo-1617137968427-85924c800a22?auto=format&fit=crop&w=600&q=80"
    IMG_POLO = "https://images.unsplash.com/photo-1611312449408-fcece27cdbb7?auto=format&fit=crop&w=600&q=80"
    IMG_BOLSO_TOTE = "https://images.unsplash.com/photo-1590874103328-eac38a683ce7?auto=format&fit=crop&w=600&q=80"
    IMG_CINTURON = "https://images.unsplash.com/photo-1553062407-98eeb64c6a62?auto=format&fit=crop&w=600&q=80"
    IMG_GAFAS_AVIADOR = "https://images.unsplash.com/photo-1508296695146-257a814070b4?auto=format&fit=crop&w=600&q=80"
    IMG_RELOJ = "https://images.unsplash.com/photo-1547996160-81dfa63595aa?auto=format&fit=crop&w=600&q=80"
    IMG_SNEAKERS = "https://images.unsplash.com/photo-1491553895911-0055eca6402d?auto=format&fit=crop&w=600&q=80"
    IMG_BOTINES_CHELSEA = "https://images.unsplash.com/photo-1520639888713-7851133b1ed0?auto=format&fit=crop&w=600&q=80"
    IMG_SANDALIAS = "https://images.unsplash.com/photo-1543163521-1bf539c55dd2?auto=format&fit=crop&w=600&q=80"

    products = [
        ("Vestido Seda Noir", "Vestido de seda natural con escote en V y corte midi. Perfecto para ocasiones especiales.", 2890, 3500, "Mujer", "Vestidos", "LUXE", "XS,S,M,L,XL", "Negro,Vino,Champagne", IMG_VESTIDO_SEDA, 50, 4.9, 128, "vestido,seda,elegante,noche", 1, 1, 0),
        ("Pantalón Wide Leg Saten", "Pantalón de satén con corte wide leg y cintura alta. Acabado espejo.", 1890, 2400, "Mujer", "Pantalones", "LUXE", "XS,S,M,L,XL", "Negro,Blanco,Nude,Azul marino", IMG_PANTALON_WIDELEG, 60, 4.7, 67, "pantalon,saten,wide-leg,elegante", 0, 1, 1),
        ("Camiseta Essential Algodón Pima", "Camiseta de algodón Pima 100% con corte perfecto. La base de todo armario.", 680, None, "Mujer", "Básicos", "ESSENTIAL", "XS,S,M,L,XL,XXL", "Blanco,Negro,Gris,Beige,Rosa", IMG_CAMISETA_MUJER, 200, 4.6, 234, "basico,algodon,casual,esencial", 0, 0, 0),
        ("Falda Midi Plisada", "Falda midi con pliegues fluidos en tejido georgette. Movimiento perfecto.", 1650, 2100, "Mujer", "Faldas", "MAISON", "XS,S,M,L", "Beige,Negro,Burdeos,Verde esmeralda", IMG_FALDA_MIDI, 45, 4.8, 91, "falda,midi,plisada,elegante", 1, 0, 1),
        ("Vestido Lencero Slip Dress", "Vestido estilo lencero en seda artificial. Minimalismo seductor.", 1450, None, "Mujer", "Vestidos", "ESSENTIAL", "XS,S,M,L", "Negro,Champagne,Rosa palo,Azul cielo", IMG_SLIP_DRESS, 55, 4.7, 78, "slip-dress,lencero,minimalista,noche", 0, 1, 0),

        ("Camisa Oxford Premium", "Camisa Oxford de algodón 100% con cuello button-down. Corte slim.", 1200, None, "Hombre", "Camisas", "ESSENTIAL", "S,M,L,XL,XXL", "Blanco,Azul celeste,Azul marino,Gris", IMG_CAMISA_OXFORD, 80, 4.7, 167, "camisa,oxford,formal,slim", 0, 0, 0),
        ("Traje Slim Fit Italiano", "Traje de corte slim en lana virgen italiana. Incluye saco y pantalón.", 8900, 11000, "Hombre", "Trajes", "MAISON", "46,48,50,52,54,56", "Azul marino,Gris Oxford,Negro,Carbón", IMG_TRAJE, 20, 4.9, 45, "traje,formal,italiano,wedding", 1, 0, 1),
        ("Polo Piqué Signature", "Polo de piqué premium con logo bordado al pecho. Elegancia casual.", 980, 1200, "Hombre", "Polos", "ESSENTIAL", "S,M,L,XL,XXL", "Blanco,Negro,Navy,Rojo,Verde", IMG_POLO, 120, 4.6, 201, "polo,casual,verano,basico", 0, 0, 1),

        ("Bolso Tote Piel Genuina", "Tote bag de piel genuina curtida en Italia. Amplio y estructurado.", 5600, 7000, "Accesorios", "Bolsos", "LUXE", "Única", "Negro,Cognac,Camel,Blanco", IMG_BOLSO_TOTE, 15, 4.9, 67, "bolso,tote,piel,lujo", 1, 0, 1),
        ("Cinturón Cuero Artesanal", "Cinturón de cuero genuino con hebilla dorada. Hecho a mano.", 1200, None, "Accesorios", "Cinturones", "MAISON", "S,M,L,XL", "Negro,Marrón,Cognac", IMG_CINTURON, 50, 4.8, 43, "cinturon,cuero,artesanal,premium", 0, 1, 0),
        ("Gafas Aviador Titanio", "Gafas de sol estilo aviador con montura de titanio y lentes polarizadas.", 3400, 4200, "Accesorios", "Gafas", "LUXE", "Única", "Dorado,Plateado,Negro mate", IMG_GAFAS_AVIADOR, 25, 4.7, 89, "gafas,aviador,titanio,polarizado", 1, 0, 1),
        ("Reloj Minimalista Suizo", "Reloj de movimiento suizo con esfera minimalista y correa de piel.", 12500, 15000, "Accesorios", "Relojes", "LUXE", "Única", "Negro/Plateado,Blanco/Dorado,Azul/Plateado", IMG_RELOJ, 10, 5.0, 56, "reloj,suizo,minimalista,lujo", 1, 0, 1),

        ("Sneakers Cuero Blanco", "Sneakers de piel full-grain con suela de goma natural. El blanco perfecto.", 2400, None, "Calzado", "Sneakers", "ESSENTIAL", "36,37,38,39,40,41,42,43,44", "Blanco,Blanco/Gris,Blanco/Tan", IMG_SNEAKERS, 40, 4.8, 178, "sneakers,cuero,blanco,casual", 1, 1, 0),
        ("Botines Chelsea Premium", "Botines estilo Chelsea de piel genuina con elásticos laterales.", 3200, 4000, "Calzado", "Botines", "MAISON", "36,37,38,39,40,41,42,43", "Negro,Marrón,Cognac", IMG_BOTINES_CHELSEA, 30, 4.7, 92, "botines,chelsea,piel,clasico", 0, 0, 1),
        ("Sandalias Strappy Tacón", "Sandalias con tiras finas y tacón de aguja. Glamour puro.", 1800, 2300, "Calzado", "Sandalias", "LUXE", "36,37,38,39,40,41", "Dorado,Plateado,Negro,Nude", IMG_SANDALIAS, 35, 4.6, 67, "sandalias,tacon,glamour,fiesta", 0, 1, 1),
    ]

    c.executemany("""
        INSERT OR IGNORE INTO products (name, description, price, original_price, category, subcategory, brand, sizes, colors, images, stock, rating, reviews, tags, featured, new_arrival, on_sale)
        VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)
    """, products)

def seed_discounts(c):
    discounts = [
        ("BIENVENIDO10", "percentage", 10, 0, 1000, None, 1),
        ("LUXE20", "percentage", 20, 3000, 500, None, 1),
        ("ENVIOGRATIS", "shipping", 100, 500, 200, None, 1),
        ("VIP30", "percentage", 30, 5000, 50, None, 1),
    ]
    c.executemany("""
        INSERT OR IGNORE INTO discount_codes (code, discount_type, discount_value, min_order, uses_left, expires_at, active)
        VALUES (?,?,?,?,?,?,?)
    """, discounts)

def get_products(category=None, subcategory=None, featured=False, new_arrival=False, on_sale=False, search=None, limit=None):
    conn = get_connection()
    c = conn.cursor()
    query = "SELECT * FROM products WHERE stock > 0"
    params = []
    if category:
        query += " AND category = ?"
        params.append(category)
    if subcategory:
        query += " AND subcategory = ?"
        params.append(subcategory)
    if featured:
        query += " AND featured = 1"
    if new_arrival:
        query += " AND new_arrival = 1"
    if on_sale:
        query += " AND on_sale = 1"
    if search:
        query += " AND (name LIKE ? OR description LIKE ? OR tags LIKE ?)"
        params.extend([f"%{search}%", f"%{search}%", f"%{search}%"])
    query += " ORDER BY featured DESC, rating DESC"
    if limit:
        query += f" LIMIT {limit}"
    c.execute(query, params)
    products = [dict(row) for row in c.fetchall()]
    conn.close()
    return products

def get_product(product_id):
    conn = get_connection()
    c = conn.cursor()
    c.execute("SELECT * FROM products WHERE id = ?", (product_id,))
    row = c.fetchone()
    conn.close()
    return dict(row) if row else None

def add_to_cart(session_id, product_id, size, color, quantity=1):
    conn = get_connection()
    c = conn.cursor()
    c.execute("SELECT id, quantity FROM cart WHERE session_id=? AND product_id=? AND size=? AND color=?",
              (session_id, product_id, size, color))
    existing = c.fetchone()
    if existing:
        c.execute("UPDATE cart SET quantity=quantity+? WHERE id=?", (quantity, existing['id']))
    else:
        c.execute("INSERT INTO cart (session_id, product_id, size, color, quantity) VALUES (?,?,?,?,?)",
                  (session_id, product_id, size, color, quantity))
    conn.commit()
    conn.close()

def get_cart(session_id):
    conn = get_connection()
    c = conn.cursor()
    c.execute("""
        SELECT c.*, p.name, p.price, p.images, p.brand, p.original_price
        FROM cart c JOIN products p ON c.product_id = p.id
        WHERE c.session_id = ?
    """, (session_id,))
    items = [dict(row) for row in c.fetchall()]
    conn.close()
    return items

def update_cart_quantity(cart_id, quantity):
    conn = get_connection()
    c = conn.cursor()
    if quantity <= 0:
        c.execute("DELETE FROM cart WHERE id=?", (cart_id,))
    else:
        c.execute("UPDATE cart SET quantity=? WHERE id=?", (quantity, cart_id))
    conn.commit()
    conn.close()

def clear_cart(session_id):
    conn = get_connection()
    c = conn.cursor()
    c.execute("DELETE FROM cart WHERE session_id=?", (session_id,))
    conn.commit()
    conn.close()

def get_cart_count(session_id):
    conn = get_connection()
    c = conn.cursor()
    c.execute("SELECT SUM(quantity) as total FROM cart WHERE session_id=?", (session_id,))
    row = c.fetchone()
    conn.close()
    return row['total'] or 0

def toggle_wishlist(session_id, product_id):
    conn = get_connection()
    c = conn.cursor()
    c.execute("SELECT id FROM wishlist WHERE session_id=? AND product_id=?", (session_id, product_id))
    if c.fetchone():
        c.execute("DELETE FROM wishlist WHERE session_id=? AND product_id=?", (session_id, product_id))
        result = False
    else:
        c.execute("INSERT INTO wishlist (session_id, product_id) VALUES (?,?)", (session_id, product_id))
        result = True
    conn.commit()
    conn.close()
    return result

def get_wishlist(session_id):
    conn = get_connection()
    c = conn.cursor()
    c.execute("""
        SELECT w.product_id, p.name, p.price, p.images, p.brand, p.rating
        FROM wishlist w JOIN products p ON w.product_id = p.id
        WHERE w.session_id=?
    """, (session_id,))
    items = [dict(row) for row in c.fetchall()]
    conn.close()
    return items

def is_in_wishlist(session_id, product_id):
    conn = get_connection()
    c = conn.cursor()
    c.execute("SELECT id FROM wishlist WHERE session_id=? AND product_id=?", (session_id, product_id))
    result = c.fetchone() is not None
    conn.close()
    return result

def create_order(session_id, cart_items, form_data, subtotal, shipping, discount, total):
    import random
    order_number = f"LX{datetime.now().strftime('%Y%m%d')}{random.randint(1000,9999)}"
    conn = get_connection()
    c = conn.cursor()
    c.execute("""
        INSERT INTO orders (order_number, session_id, full_name, email, phone, address, city, state, zip_code, country,
                            subtotal, shipping, discount, total, payment_method, payment_status, order_status)
        VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?,'card','completed','processing')
    """, (order_number, session_id, form_data['full_name'], form_data['email'],
          form_data.get('phone',''), form_data['address'], form_data['city'],
          form_data.get('state',''), form_data.get('zip_code',''), form_data.get('country','México'),
          subtotal, shipping, discount, total))
    order_id = c.lastrowid
    for item in cart_items:
        c.execute("""
            INSERT INTO order_items (order_id, product_id, product_name, size, color, quantity, price)
            VALUES (?,?,?,?,?,?,?)
        """, (order_id, item['product_id'], item['name'], item['size'], item['color'], item['quantity'], item['price']))
    conn.commit()
    conn.close()
    clear_cart(session_id)
    return order_number

def get_order(order_number):
    conn = get_connection()
    c = conn.cursor()
    c.execute("SELECT * FROM orders WHERE order_number=?", (order_number,))
    order = c.fetchone()
    if not order:
        conn.close()
        return None
    order = dict(order)
    c.execute("SELECT * FROM order_items WHERE order_id=?", (order['id'],))
    order['items'] = [dict(r) for r in c.fetchall()]
    conn.close()
    return order

def validate_discount(code, order_total):
    conn = get_connection()
    c = conn.cursor()
    c.execute("SELECT * FROM discount_codes WHERE code=? AND active=1 AND uses_left > 0", (code.upper(),))
    row = c.fetchone()
    conn.close()
    if not row:
        return None, "Código no válido"
    d = dict(row)
    if order_total < d['min_order']:
        return None, f"Mínimo de compra ${d['min_order']:,.0f}"
    return d, "OK"

def get_reviews(product_id):
    conn = get_connection()
    c = conn.cursor()
    c.execute("SELECT * FROM reviews WHERE product_id=? ORDER BY created_at DESC LIMIT 5", (product_id,))
    reviews = [dict(r) for r in c.fetchall()]
    conn.close()
    if not reviews:
        reviews = [
            {"user_name": "María G.", "rating": 5, "comment": "¡Increíble calidad! La tela es suave y el corte es perfecto.", "created_at": "2025-05-10"},
            {"user_name": "Carlos R.", "rating": 4, "comment": "Muy buen producto, llegó rápido y bien empaquetado.", "created_at": "2025-05-08"},
            {"user_name": "Ana L.", "rating": 5, "comment": "Exactamente como en las fotos. Totalmente recomendado.", "created_at": "2025-05-01"},
        ]
    return reviews
