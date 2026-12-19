--1. Comprobar IDs duplicados en categorias
SELECT id_categoria, COUNT(*)
FROM categorias
GROUP BY id_categoria
HAVING COUNT(*) > 1;


-- 2. Comprobar IDs duplicados en proveedores
SELECT id_proveedor, COUNT(*)
FROM proveedores
GROUP BY id_proveedor
HAVING COUNT(*) > 1;


-- 3. Comprobar IDs duplicados en piezas
SELECT id_pieza, COUNT(*)
FROM piezas
GROUP BY id_pieza
HAVING COUNT(*) > 1;


-- 4. Comprobar campos obligatorios vacíos o nulos en categorias
SELECT *
FROM categorias
WHERE id_categoria IS NULL
   OR codigo_categoria IS NULL
   OR TRIM(codigo_categoria) = ''
   OR nombre IS NULL
   OR TRIM(nombre) = '';


-- 5. Comprobar campos obligatorios vacíos o nulos en proveedores
SELECT *
FROM proveedores
WHERE id_proveedor IS NULL
   OR codigo_proveedor IS NULL
   OR TRIM(codigo_proveedor) = ''
   OR nombre IS NULL
   OR TRIM(nombre) = ''
   OR direccion IS NULL
   OR TRIM(direccion) = ''
   OR ciudad IS NULL
   OR TRIM(ciudad) = ''
   OR provincia IS NULL
   OR TRIM(provincia) = '';

-- 6. Comprobar campos obligatorios vacíos o nulos en piezas
SELECT *
FROM piezas
WHERE id_pieza IS NULL
   OR codigo_pieza IS NULL
   OR TRIM(codigo_pieza) = ''
   OR nombre IS NULL
   OR TRIM(nombre) = ''
   OR color IS NULL
   OR TRIM(color) = ''
   OR precio IS NULL
   OR id_categoria IS NULL;


-- 7. Comprobar suministros sin proveedor existente
SELECT s.*
FROM suministros s
LEFT JOIN proveedores p
    ON s.id_proveedor = p.id_proveedor
WHERE p.id_proveedor IS NULL;


-- 8. Comprobar suministros sin pieza existente
SELECT s.*
FROM suministros s
LEFT JOIN piezas p
    ON s.id_pieza = p.id_pieza
WHERE p.id_pieza IS NULL;


-- 9. Comprobar cantidades no positivas
SELECT *
FROM suministros
WHERE cantidad <= 0
   OR cantidad IS NULL;
-- Comprobar fechas de suministro vacías o nulas
SELECT *
FROM suministros
WHERE fecha_suministro IS NULL
   OR TRIM(fecha_suministro) = '';


-- 10. Comprobar precios negativos
SELECT *
FROM piezas
WHERE precio <= 0;


-- 11. Comprobar fechas futuras
SELECT *
FROM suministros
WHERE fecha_suministro > DATE('now');

-- 12. Comprobar suministros duplicados
SELECT id_proveedor, id_pieza, fecha_suministro, COUNT(*)
FROM suministros
GROUP BY id_proveedor, id_pieza, fecha_suministro
HAVING COUNT(*) > 1;