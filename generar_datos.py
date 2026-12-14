from faker import Faker
import random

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
    registro={"id_categoria": i+1,
              "nombre": categoria}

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


for i in range(100):
    pieza={"id_pieza": i + 1,
        "nombre": random.choice(nombres_piezas),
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

for i in range(3000):

    dias_entre_fechas = (fecha_fin - fecha_inicio).days

    fecha_suministro = fecha_inicio + timedelta(
        days=random.randint(0, dias_entre_fechas)
    )

    suministro = {
        "id_suministro": i + 1,
        "id_proveedor": random.randint(1, 30),
        "id_pieza": random.randint(1, 100),
        "fecha": fecha_suministro.isoformat(),
        "cantidad": random.randint(1, 500)
    }

    suministros.append(suministro)

print("\nLISTADO DE SUMINISTROS")

for suministro in suministros[:10]:
    print(suministro)

print("\nTotal de suministros generados:", len(suministros))
