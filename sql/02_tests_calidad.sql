-- 1. Piezas sin categoría válida
SELECT * FROM piezas p
LEFT JOIN categorias c ON p.id_categoria = c.id_categoria
WHERE c.id_categoria IS NULL;

-- 2. Suministros con proveedor o pieza inexistente
SELECT * FROM suministros s
LEFT JOIN proveedores pr ON s.id_proveedor = pr.id_proveedor
LEFT JOIN piezas p ON s.id_pieza = p.id_pieza
WHERE pr.id_proveedor IS NULL OR p.id_pieza IS NULL;

-- 3. Precios o cantidades nulos o no positivos
SELECT * FROM piezas WHERE precio IS NULL OR precio <= 0;
SELECT * FROM suministros WHERE cantidad IS NULL OR cantidad <= 0;

-- 4. Fechas futuras o mal formateadas (YYYY-MM-DD)
SELECT * FROM suministros
WHERE fecha_suministro > date('now')
   OR fecha_suministro NOT GLOB '[0-9][0-9][0-9][0-9]-[0-9][0-9]-[0-9][0-9]';

-- 5. Duplicados en códigos únicos de negocio
SELECT codigo_categoria, COUNT(*) FROM categorias GROUP BY codigo_categoria HAVING COUNT(*) > 1;
SELECT codigo_proveedor, COUNT(*) FROM proveedores GROUP BY codigo_proveedor HAVING COUNT(*) > 1;
SELECT codigo_pieza, COUNT(*) FROM piezas GROUP BY codigo_pieza HAVING COUNT(*) > 1;
