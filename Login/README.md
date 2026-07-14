# Login - Gestión de clientes y provincias

Proyecto académico desarrollado con Flask y MySQL para gestionar clientes y provincias desde una interfaz web sencilla.

## Funcionalidades

- Pantalla de inicio con navegación principal.
- Alta de provincias con comprobación de duplicados.
- Alta de clientes asociados a una provincia.
- Consulta de clientes con datos relacionados de provincia.
- Interfaz visual con Bootstrap y recursos estáticos propios.

## Tecnologías

- Python
- Flask
- MySQL
- HTML
- CSS
- Bootstrap

## Estructura

```text
Login/
├── app.py
├── static/
│   └── img/
│       ├── acm.png
│       └── clientes.jfif
└── templates/
    ├── index.html
    ├── alta_clientes.html
    ├── alta_provincias.html
    └── consulta_clientes.html
```

## Ejecución local

1. Instalar dependencias:

```bash
pip install -r requirements.txt
```

2. Crear/importar la base de datos MySQL usando `login.sql`.

3. Configurar conexión si no se usan los valores por defecto (o crear un `.env` desde `.env.example`):

```bash
set DB_HOST=localhost
set DB_USER=root
set DB_PASSWORD=
set DB_NAME=login
```

4. Ejecutar:

```bash
python app.py
```

5. Abrir en el navegador:

```text
http://127.0.0.1:5000/
```

## Base de datos

- Archivo SQL incluido: `login.sql`.
- Contiene tablas `clientes` y `provincias` con datos de ejemplo.

## Mejoras aplicadas

- Consultas SQL parametrizadas para evitar inyección SQL.
- Configuración de base de datos mediante variables de entorno o archivo `.env`.
- Modo debug desactivado por defecto.

Para activar debug en desarrollo:

```bash
set FLASK_DEBUG=1
python app.py
```
