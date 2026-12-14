# AI_LOG · Team Challenge SQL (Murder Mystery y Shoppy)

Este registro no cuenta para la nota. Sirve para ver dónde vais solos y dónde os apoyáis. Si no habéis usado IA en una parte, dejad el nivel en 0: también es un dato útil.

**Grupo:** Samuel Hostalet, Diego Rodriguez y Elisa Serna

**Herramientas usadas:** ChatGPT
> El repositorio es público: no pongáis datos personales, IDs de proyecto ni contraseñas en los prompts que copiéis aquí.

## Resumen por parte

Niveles: **0** sin IA · **1** consulta puntual, el trabajo es nuestro · **2** la IA escribe partes y las adaptamos · **3** casi todo lo escribe la IA

| Parte | Quién la ha llevado | Nivel de IA (0-3) | Nº de prompts | ¿Lo podríais repetir sin IA? (sí / en parte / no) |
|---|---|---|---|---|
| I · Murder Mystery | Samuel Hostalet| 1| 5| Sí|
| II · Diseño del modelo | Diego Rodriguez| | | |
| II · Esquema SQL | | | | |
| II · Datos sintéticos y tests | Elisa Serna | | | |
| III · BigQuery | TODOS| | | |

## Registro de prompts

Copiad este bloque por cada prompt que haya influido en vuestro trabajo.

### Parte I · Prompt 1

- **Objetivo:** Veridicar que la syntaxis y la lógica estaba correcta. Y que me diera feedback. Resolver duda de comandos(se que hay uno pero no sé la syntaxis)
- **Prompt:** Vale, tengo dos consultas que aparecen en dos diferentes tablas. Es decir, vale, vamos a ir por pasos y te lo voy a explicar lo que quiero hacer. Y no me digas nada y te digo yo, pruebo a hacerlo yo. Si hay un error ya te lo paso y ya está. Vale. Tenemos el número de licencia, applied number. Y el la membresía gold. Que entiendo que está en membership status. Corrígeme si no es así. Entonces, ahora tengo que hacer dos preguntas a dos diferentes tablas. Y para ello necesito el ID del person. ¿Cómo hago para hacer dos joins? ¿O cómo se hace esto?  
- **Prompt 2:** consulta("""
SELECT *
FROM person AS a
INNER JOIN drivers_license AS b
    ON a.id = b.id
INNER JOIN get_fit_now_member AS c
    ON a.id = c.id
WHERE b.drivers_license = %H42W%
OR c.membership_status = 'gold'
""")
- **Respuesta relevante:** Corrección de algunos comandos
- **Cambios:** Cambiar identificadores de "personas". Cambiar "=" por "LIKE"
- **Comprobación:** Ejecutarlo en la consola
- **Decisión propia:** Lá lógica y el esqueleto del prompt
