# 🏎️ F1 Hub

Aplicación web desarrollada con **Django** que permite consultar y administrar información relacionada con la Fórmula 1, incluyendo pilotos, escuderías y temporadas.

El proyecto corresponde a la evolución de una aplicación desarrollada inicialmente para la Evaluación Sumativa N.º 2 de Programación Back End. Posteriormente incorporó autenticación, gestión de usuarios, permisos y administración personalizada de datos para la Evaluación Sumativa N.º 3. Para la Evaluación Sumativa N.º 4 se incorporó una API RESTful con autenticación JWT, control de acceso y documentación mediante Swagger.

## Funcionalidades

- Visualización de pilotos y escuderías mediante tarjetas Bootstrap.
- Búsqueda de pilotos y escuderías.
- Selección y consulta de temporadas.
- Mantenedores personalizados para pilotos y escuderías.
- Operaciones CRUD: crear, consultar, modificar y eliminar registros.
- Gestión de relaciones entre pilotos, escuderías y temporadas.
- Registro de participaciones de pilotos en distintas temporadas.
- Inicio y cierre de sesión.
- Creación y gestión de usuarios.
- Recuperación de contraseñas mediante enlaces seguros.
- Acceso diferenciado según el perfil del usuario.
- Protección de vistas mediante permisos y autenticación.
- API RESTful para consultar y administrar pilotos, escuderías y participaciones.
- Autenticación mediante JSON Web Tokens (JWT).
- Control de permisos para las operaciones de la API.
- Documentación y pruebas de endpoints mediante Swagger UI.

## Perfiles de usuario

El sistema contempla tres perfiles con distintos niveles de acceso en la aplicación web:

| Perfil | Permisos principales |
|---|---|
| Administrador | Gestión de usuarios, pilotos y escuderías. |
| Supervisor | Administración de pilotos y escuderías. |
| Administrativo | Consulta de información sin permisos de modificación. |

Cada perfil cuenta con un panel de usuario que presenta las opciones disponibles según sus permisos.

### Permisos de la API

La API utiliza permisos personalizados para controlar las operaciones según el grupo del usuario autenticado:

| Perfil | GET | POST | PUT | DELETE |
|---|---|---|---|---|
| Administrador | Sí | Sí | Sí | Sí |
| Administrativo | Sí | No | No | No |

Los usuarios sin autorización no pueden acceder a los endpoints protegidos. Las solicitudes que intentan realizar operaciones no permitidas reciben una respuesta HTTP `403 Forbidden`.

## Tecnologías utilizadas

| Tecnología | Función |
|---|---|
| Python | Lenguaje de programación |
| Django | Framework web, autenticación y ORM |
| Django REST Framework | Desarrollo de la API REST |
| SimpleJWT | Autenticación mediante JWT |
| drf-spectacular | Generación de documentación OpenAPI |
| Swagger UI | Documentación y pruebas de endpoints |
| HTML, CSS y Bootstrap | Interfaz de usuario |
| SQLite | Base de datos para desarrollo local |
| MariaDB | Base de datos relacional en AWS |
| phpMyAdmin | Verificación de tablas y registros |
| Git y GitHub | Control de versiones |
| AWS EC2 | Infraestructura cloud |
| Ubuntu | Sistema operativo del servidor |
| Gunicorn | Servidor de aplicaciones |
| Nginx | Servidor web y proxy inverso |

## Estructura del proyecto

```text
F1_Project/
├── escuderias/
│   ├── serializers.py
│   └── ...
├── f1_hub/
├── old_data/
├── pilotos/
│   ├── serializers.py
│   └── ...
├── usuarios/
│   ├── permissions.py
│   └── ...
├── static/
├── templates/
├── manage.py
├── requirements.txt
└── README.md
```

Las aplicaciones principales son:

- **pilotos:** administra la información de pilotos, temporadas y participaciones.
- **escuderias:** administra los equipos de Fórmula 1 y sus datos.
- **usuarios:** gestiona la autenticación, los perfiles, la creación de usuarios y la recuperación de contraseñas.

## Modelos de datos

El proyecto utiliza cuatro entidades principales:

- **Piloto:** nombre, nacionalidad, fotografía e información.
- **Escuderia:** nombre, país, logotipo e información.
- **Temporada:** año y descripción.
- **ParticipacionPiloto:** relaciona un piloto con una escudería durante una temporada e incluye su número de competición.

Las relaciones se implementan mediante claves foráneas de Django ORM, permitiendo mantener la integridad de los datos y gestionar las participaciones entre entidades relacionadas.

## API RESTful

La API fue desarrollada utilizando Django REST Framework y permite consultar, crear, modificar y eliminar registros mediante solicitudes HTTP.

### Endpoints disponibles

| Recurso | Endpoint | Operaciones |
|---|---|---|
| Pilotos | `/pilotos/api/pilotos/` | GET, POST |
| Pilotos (detalle) | `/pilotos/api/pilotos/{id}/` | GET, PUT, PATCH, DELETE |
| Escuderías | `/escuderias/api/escuderias/` | GET, POST |
| Escuderías (detalle) | `/escuderias/api/escuderias/{id}/` | GET, PUT, PATCH, DELETE |
| Participaciones | `/pilotos/api/participaciones/` | GET, POST |
| Participaciones (detalle) | `/pilotos/api/participaciones/{id}/` | GET, PUT, PATCH, DELETE |

Las respuestas de la API utilizan formato JSON y códigos HTTP para indicar el resultado de cada operación.

Algunos códigos utilizados son:

- `200 OK`: solicitud procesada correctamente.
- `201 Created`: registro creado correctamente.
- `204 No Content`: registro eliminado correctamente.
- `401 Unauthorized`: falta autenticación válida.
- `403 Forbidden`: el usuario autenticado no tiene permisos suficientes.
- `404 Not Found`: recurso no encontrado.

### Autenticación JWT

La API utiliza JSON Web Tokens mediante SimpleJWT para proteger los endpoints.

Los endpoints de autenticación son:

| Endpoint | Método | Función |
|---|---|---|
| `/api/token/` | POST | Obtener Access Token y Refresh Token. |
| `/api/token/refresh/` | POST | Obtener un nuevo Access Token utilizando el Refresh Token. |

Para acceder a los recursos protegidos se debe enviar el Access Token en la cabecera de autorización:

```http
Authorization: Bearer <access_token>
```

La configuración establece una duración de 30 minutos para el Access Token y un día para el Refresh Token.

### Documentación con Swagger

La API cuenta con documentación interactiva generada mediante drf-spectacular y Swagger UI.

En el entorno local se puede acceder desde:

```text
http://127.0.0.1:8000/api/docs/
```

Desde Swagger es posible:

- Consultar los endpoints disponibles.
- Revisar los parámetros y estructuras JSON.
- Obtener y utilizar la autenticación JWT.
- Ejecutar solicitudes GET, POST, PUT, PATCH y DELETE.
- Revisar las respuestas y códigos HTTP.

## Instalación local

### 1. Clonar el repositorio

```bash
git clone https://github.com/shinyx17/F1_Project.git
cd F1_Project
```

### 2. Crear y activar un entorno virtual

En Windows:

```powershell
python -m venv .venv
.\.venv\Scripts\activate
```

En Linux:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Instalar dependencias

```bash
pip install -r requirements.txt
```

### 4. Configurar variables de entorno

Crear un archivo `.env` en la raíz del proyecto:

```env
DJANGO_SECRET_KEY=tu_clave_secreta
DJANGO_DEBUG=True
DJANGO_ALLOWED_HOSTS=127.0.0.1,localhost
```

Por defecto, el proyecto utiliza SQLite si no se definen las variables de conexión a MariaDB.

Para utilizar MariaDB, configurar también:

```env
DB_NAME=nombre_base_datos
DB_USER=usuario
DB_PASSWORD=contraseña
DB_HOST=localhost
DB_PORT=3306
```

**Importante:** nunca subir el archivo `.env` ni las contraseñas al repositorio.

### 5. Aplicar migraciones

```bash
python manage.py migrate
```

### 6. Importar datos iniciales

Si se dispone del conjunto de datos iniciales del proyecto:

```bash
python manage.py importar_datos
```

### 7. Iniciar el servidor de desarrollo

```bash
python manage.py runserver
```

Abrir `http://127.0.0.1:8000/` en el navegador.

Para crear un usuario administrador inicial:

```bash
python manage.py createsuperuser
```

## Recuperación de contraseñas

El sistema incorpora el mecanismo de recuperación de contraseñas de Django, que permite:

1. Solicitar la recuperación desde el inicio de sesión.
2. Generar un enlace con un token de seguridad.
3. Validar el enlace antes de permitir el cambio.
4. Registrar una nueva contraseña.
5. Confirmar que la contraseña fue actualizada correctamente.

Durante las pruebas locales se utiliza el backend de correo por consola de Django, que permite visualizar los mensajes y enlaces generados directamente en la terminal. Para el envío real de correos se requiere configurar un servicio SMTP.

## Despliegue en AWS

La aplicación fue desplegada en una instancia **Amazon EC2 con Ubuntu 24.04 LTS**.

Su arquitectura utiliza:

1. **Nginx:** recibe las solicitudes HTTP.
2. **Gunicorn:** ejecuta la aplicación Django.
3. **Django ORM:** gestiona las consultas y operaciones sobre los modelos.
4. **MariaDB:** almacena la información de manera persistente.
5. **phpMyAdmin:** permite verificar la estructura y los registros de la base de datos.

Gunicorn está configurado como servicio de `systemd` para iniciarse automáticamente con la instancia.

El acceso administrativo a phpMyAdmin se realiza mediante un túnel SSH.

La dirección IP pública de EC2 puede cambiar cuando la instancia se detiene y vuelve a iniciarse.

## Control de versiones

El código fuente se administra mediante Git y GitHub, utilizando commits para registrar los avances y cambios del proyecto.

**Repositorio:** https://github.com/shinyx17/F1_Project

## Uso de inteligencia artificial

Durante el desarrollo se utilizó ChatGPT como herramienta de apoyo para:

- Orientar la implementación de modelos y relaciones.
- Revisar configuraciones de Django.
- Resolver errores de desarrollo y despliegue.
- Apoyar la configuración de AWS, Gunicorn, Nginx y MariaDB.
- Apoyar la implementación de serializers, endpoints, permisos y autenticación JWT.
- Elaborar documentación técnica.

Las soluciones propuestas fueron aplicadas y comprobadas mediante pruebas del proyecto.

## Estado del proyecto

F1 Hub cuenta con visualización pública de información, mantenedores personalizados, gestión de usuarios, autenticación, permisos diferenciados, recuperación de contraseñas y una transacción entre entidades relacionadas.

Además, incorpora una API RESTful protegida mediante JWT, con operaciones CRUD, permisos personalizados y documentación interactiva mediante Swagger UI.

El proyecto utiliza persistencia mediante una base de datos relacional y contempla su despliegue en infraestructura AWS EC2.

Proyecto desarrollado con fines académicos para la asignatura **Programación Back End**.