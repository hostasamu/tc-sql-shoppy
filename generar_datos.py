import sqlite3
import random
from datetime import date, timedelta
from pathlib import Path
from faker import Faker

fake = Faker("es_ES")
random.seed(42)
Faker.seed(42)

DB_PATH = Path("data/shoppy.db")
SCHEMA_PATH = Path("sql/01_esquema.sql")

DB_PATH.parent.mkdir(parents=True, exist_ok=True)
if DB_PATH.exists():
    DB_PATH.unlink()

conn = sqlite3.connect(DB_PATH)
conn.execute("PRAGMA foreign_keys = ON;")

with open(SCHEMA_PATH, "r", encoding="utf-8") as f:
    conn.executescript(f.read())

categorias = [
    ("CAT-001", "Tornillería y Fijación"),
    ("CAT-002", "Hidráulica y Neumática"),
    ("CAT-003", "Electricidad e Iluminación"),
    ("CAT-004", "Herramienta Manual"),
    ("CAT-005", "Rodamientos y Transmisión"),
    ("CAT-006", "Seguridad y Protección EPI"),
]
conn.executemany("INSERT INTO categorias (codigo_categoria, nombre) VALUES (?, ?)", categorias)

proveedores = []
for i in range(1, 31):
    proveedores.append((
        f"PROV-{i:03d}",
        fake.company(),
        fake.street_address(),
        fake.city(),
        fake.state()
    ))
conn.executemany(
    "INSERT INTO proveedores (codigo_proveedor, nombre, direccion, ciudad, provincia) VALUES (?, ?, ?, ?, ?)",
    proveedores
)

tipos_pieza = ["Tornillo hexagonal", "Tuerca autoblocante", "Arandela plana", "Válvula antirretorno", "Sensor inductivo", "Rodamiento rígido", "Correa dentada", "Cable apantallado", "Llave dinamométrica", "Guante anticorte"]
colores = ["Acero", "Negro", "Azul", "Rojo", "Amarillo", "Gris", "Verde", "Blanco"]
piezas = []
for i in range(1, 101):
    nombre = f"{random.choice(tipos_pieza)} M{random.randint(4, 24)}-{i}"
    piezas.append((
        f"PZ-{i:04d}",
        nombre,
        random.choice(colores),
        round(random.uniform(0.50, 250.00), 2),
        random.randint(1, 6)
    ))
conn.executemany(
    "INSERT INTO piezas (codigo_pieza, nombre, color, precio, id_categoria) VALUES (?, ?, ?, ?, ?)",
    piezas
)

hoy = date.today()
inicio = hoy - timedelta(days=730)
suministros = []
for _ in range(3000):
    fecha = inicio + timedelta(days=random.randint(0, 730))
    suministros.append((
        random.randint(1, 30),
        random.randint(1, 100),
        fecha.isoformat(),
        random.randint(1, 500)
    ))
conn.executemany(
    "INSERT INTO suministros (id_proveedor, id_pieza, fecha_suministro, cantidad) VALUES (?, ?, ?, ?)",
    suministros
)

conn.commit()
conn.close()
print("Base de datos data/shoppy.db generada correctamente.")
