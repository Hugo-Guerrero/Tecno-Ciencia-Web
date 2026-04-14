/*
 * Datos iniciales de la Base de Datos
 */

-- Insertar usuarios de prueba
INSERT INTO usuarios (nombre, email, contraseña, activo) VALUES
('Admin', 'admin@example.com', 'hashed_password_admin', TRUE),
('Juan Pérez', 'juan@example.com', 'hashed_password_juan', TRUE),
('María González', 'maria@example.com', 'hashed_password_maria', TRUE),
('Carlos López', 'carlos@example.com', 'hashed_password_carlos', TRUE);

-- Insertar productos de prueba
INSERT INTO productos (nombre, descripcion, precio, stock, activo) VALUES
('Laptop HP', 'Laptop HP 15 pulgadas', 80000000, 5, TRUE),
('Mouse inalámbrico', 'Mouse inalámbrico logitech', 2500000, 25, TRUE),
('Teclado mecánico', 'Teclado mecánico RGB', 4500000, 10, TRUE),
('Monitor LG 24', 'Monitor LG 24 pulgadas FHD', 6000000, 8, TRUE),
('Headset Gamer', 'Headset Gamer con micrófono', 3500000, 15, TRUE);

-- Insertar pedidos de prueba
INSERT INTO pedidos (usuario_id, estado, total) VALUES
(2, 'completado', 82500000),
(3, 'pendiente', 4500000),
(4, 'procesando', 11000000);

-- Insertar detalles de pedidos
INSERT INTO pedido_detalles (pedido_id, producto_id, cantidad, precio_unitario, subtotal) VALUES
(1, 1, 1, 80000000, 80000000),
(1, 2, 1, 2500000, 2500000),
(2, 3, 1, 4500000, 4500000),
(3, 4, 1, 6000000, 6000000),
(3, 5, 1, 3500000, 3500000);
