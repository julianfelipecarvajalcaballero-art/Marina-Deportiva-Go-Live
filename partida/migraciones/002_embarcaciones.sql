CREATE TABLE embarcaciones (
    id integer GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    nombre varchar(80) NOT NULL,
    titular varchar(80) NOT NULL,
    amarre varchar(10) NOT NULL UNIQUE,
    servicio varchar(40) NOT NULL,
    imagen text NOT NULL
);

INSERT INTO embarcaciones (nombre, titular, amarre, servicio, imagen) VALUES
    ('Brisa del Sur', 'Club Gaviota', 'A-12', 'Mantenimiento', 'brisa-del-sur.jpg'),
    ('Luna de Sal', 'Club Arrecife', 'B-04', 'Limpieza', 'luna-de-sal.jpg'),
    ('Horizonte Azul', 'Club Coral', 'C-08', 'Combustible', 'horizonte-azul.jpg'),
    ('Faro Norte', 'Club Pleamar', 'A-03', 'Electricidad', 'faro-norte.jpg'),
    ('Vela Clara', 'Club Arena', 'D-11', 'Agua', 'vela-clara.jpg'),
    ('Marea Serena', 'Club Bahía', 'B-07', 'Reparación', 'marea-serena.jpg');
