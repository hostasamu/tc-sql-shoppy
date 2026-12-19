from faker import Faker
import random
import sqlite3

from pathlib import Path

ruta_proyecto = Path(__file__).resolve().parent
ruta_sql = ruta_proyecto / "sql" / "01_esquema.sql"
ruta_db = ruta_proyecto / "data" / "shoppy.db"


fake = Faker("es_ES")

Faker.seed(42)
random.seed(42)

#provincias espaniolas ya que la configuracion de Faker(es_ES) no permite la funcion de faker.province

provincias = [
    "Álava", "Albacete", "Alicante", "Almería",
    "Asturias", "Ávila", "Badajoz", "Barcelona",
    "Burgos", "Cáceres", "Cádiz", "Cantabria",
    "Castellón", "Ciudad Real", "Córdoba", "A Coruña",
    "Cuenca", "Girona", "Granada", "Guadalajara",
    "Guipúzcoa", "Huelva", "Huesca", "Illes Balears",
    "Jaén", "León", "Lleida", "Lugo",
    "Madrid", "Málaga", "Murcia", "Navarra",
    "Ourense", "Palencia", "Las Palmas", "Pontevedra",
    "La Rioja", "Salamanca", "Santa Cruz de Tenerife",
    "Segovia", "Sevilla", "Soria", "Tarragona",
    "Teruel", "Toledo", "Valencia", "Valladolid",
    "Vizcaya", "Zamora", "Zaragoza"
]

#parejas de ciudad, provincia
ciudades_provincias = [
    ("Madrid", "Madrid"),
    ("Barcelona", "Barcelona"),
    ("Valencia", "Valencia"),
    ("Sevilla", "Sevilla"),
    ("Zaragoza", "Zaragoza"),
    ("Málaga", "Málaga"),
    ("Murcia", "Murcia"),
    ("Bilbao", "Vizcaya"),
    ("A Coruña", "A Coruña"),
    ("Vigo", "Pontevedra"),
    ("Oviedo", "Asturias"),
    ("Santander", "Cantabria"),
    ("Pamplona", "Navarra"),
    ("Logroño", "La Rioja"),
    ("Granada", "Granada"),
    ("Córdoba", "Córdoba"),
    ("Alicante", "Alicante"),
    ("Cádiz", "Cádiz"),
    ("Girona", "Girona"),
    ("Tarragona", "Tarragona"),
]

ciudad, provincia = random.choice(ciudades_provincias)

#Crear datos ficticios
print("Nombre de empresa:", fake.company())
print("Dirección:", fake.street_address())
print("Ciudad:", ciudad)
print("Provincia:", provincia)


#Generar los proveedores
proveedores=[]

for i in range(30):
    
    ciudad,provincia= random.choice(ciudades_provincias)
    
    proveedor={"id_proveedor":i+1,
		"codigo_proveedor": f"PROV{i+1:03d}",
               "nombre": fake.company(),
               "direccion": fake.street_address(),
               "ciudad": ciudad,
               "provincia": provincia,
               "email": fake.company_email(),
               "telefono": fake.phone_number(),
               }
    proveedores.append(proveedor)

print("\nLISTADO DE PROVEEDORES")

for proveedor in proveedores:
    print(proveedor)


#categorias
categorias = [
    "Ordenadores",
    "Periféricos",
    "Componentes",
    "Almacenamiento",
    "Telefonía",
    "Redes"
]
lista_categorias=[]

for i, categoria in enumerate(categorias):
    registro = {
        "id_categoria": i + 1,
        "codigo_categoria": f"CAT{i+1:03d}",
        "nombre": categoria
    }

    lista_categorias.append(registro)

print("\nLISTADO DE CATEGORÍAS")

for categoria in lista_categorias:
    print(categoria)


#Piezas
piezas=[]
nombres_piezas=[
    "Portátil", "Teclado", "Ratón", "Monitor",
    "Procesador", "Memoria RAM", "Disco SSD",
    "Tarjeta gráfica", "Placa base", "Auriculares",
    "Router", "Teléfono móvil", "Disco duro",
    "Webcam", "Impresora"
]


colores = ["Negro", "Blanco", "Gris", "Azul", "Rojo", "Plateado"]

for i in range(100):
    pieza={"id_pieza": i + 1,
        "codigo_pieza": f"PIE{i+1:03d}",
        "nombre": random.choice(nombres_piezas),
        "color": random.choice(colores),
        "id_categoria": random.choice(lista_categorias)["id_categoria"],
        "precio": round(random.uniform(10, 1500), 2)
    }

    piezas.append(pieza)

print("\nLISTADO DE PIEZAS")
for pieza in piezas:
    print(pieza)

from datetime import date, timedelta

suministros = []

fecha_inicio = date(2024, 1, 1)
fecha_fin = date(2025, 12, 31)

combinaciones_usadas = set()

for i in range(3000):

    while True:
        dias_entre_fechas = (fecha_fin - fecha_inicio).days

        fecha_suministro = fecha_inicio + timedelta(
            days=random.randint(0, dias_entre_fechas)
        )

        id_proveedor = random.randint(1, 30)
        id_pieza = random.randint(1, 100)

        combinacion = (
            id_proveedor,
            id_pieza,
            fecha_suministro.isoformat()
        )

        if combinacion not in combinaciones_usadas:
            combinaciones_usadas.add(combinacion)
            break

    suministro = {
        "id_suministro": i + 1,
        "id_proveedor": id_proveedor,
        "id_pieza": id_pieza,
        "fecha_suministro": fecha_suministro.isoformat(),
        "cantidad": random.randint(1, 500)
    }

    suministros.append(suministro)

print("\nLISTADO DE SUMINISTROS")

for suministro in suministros[:10]:
    print(suministro)

print("\nTotal de suministros generados:", len(suministros))

# Conectar con la base de datos
conexion = sqlite3.connect(ruta_db)

print("Conexión con la base de datos establecida")

# Leer el esquema SQL
with open(ruta_sql, "r", encoding="utf-8") as archivo:
    esquema = archivo.read()

# Ejecutar el esquema y crear las tablas
conexion.executescript(esquema)

print("Tablas creadas correctamente")

for proveedor in proveedores:
    conexion.execute("""
        INSERT INTO proveedores
        (codigo_proveedor, nombre, direccion, ciudad, provincia)
        VALUES (?, ?, ?, ?, ?)
    """, (
        proveedor["codigo_proveedor"],
        proveedor["nombre"],
        proveedor["direccion"],
        proveedor["ciudad"],
        proveedor["provincia"]
    ))

print("Proveedores insertados correctamente")

for categoria in lista_categorias:
    conexion.execute("""
        INSERT INTO categorias
        (codigo_categoria, nombre)
        VALUES (?, ?)
    """, (
        categoria["codigo_categoria"],
        categoria["nombre"]
    ))

print("Categorías insertadas correctamente")

for pieza in piezas:
    conexion.execute("""
        INSERT INTO piezas
        (codigo_pieza, nombre, color, precio, id_categoria)
        VALUES (?, ?, ?, ?, ?)
    """, (
        pieza["codigo_pieza"],
        pieza["nombre"],
        pieza["color"],
        pieza["precio"],
        pieza["id_categoria"]
    ))

print("Piezas insertadas correctamente")

for suministro in suministros:
    conexion.execute("""
        INSERT INTO suministros
        (id_proveedor, id_pieza, fecha_suministro, cantidad)
        VALUES (?, ?, ?, ?)
    """, (
        suministro["id_proveedor"],
        suministro["id_pieza"],
        suministro["fecha_suministro"],
        suministro["cantidad"]
    ))

print("Suministros insertados correctamente")

# Guardar los cambios
conexion.commit()

# Cerrar la conexión
conexion.close()

print("Base de datos creada y rellenada correctamente")