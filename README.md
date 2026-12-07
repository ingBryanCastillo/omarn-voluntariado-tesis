<p align="center"><img src="assets/portada.svg" width="100%" alt="OMARN Voluntariado, proyecto de tesis: plataforma web para el voluntariado ambiental municipal. React, Flask, MySQL, JWT y roles, Python."></p>

Plataforma web para gestionar el voluntariado ambiental de la Oficina Municipal de Ambiente y Recursos Naturales (OMARN): jornadas de reforestación y limpieza, inscripción y participación de voluntarios, puntos y ranking, noticias, solicitudes y mensajes de contacto.

> Copia del código para fines académicos. No incluye datos reales, credenciales ni archivos subidos por usuarios.

## Funcionalidades

- Registro e inicio de sesión con roles: **administrador**, **voluntario** y **personal**.
- Creación y administración de jornadas a partir de un catálogo (reforestación, limpieza, inspección).
- Participaciones con confirmación de asistencia y **puntos** por jornada; ranking de voluntarios destacados.
- Publicación de noticias con imágenes.
- Solicitudes de voluntarios con archivos adjuntos.
- Formulario de contacto y bandeja de mensajes para el personal.
- Tareas programadas de limpieza en el servidor.

## Tecnologías

| Parte | Tecnología |
|---|---|
| Frontend | React |
| Backend | Python, Flask, JWT, bcrypt |
| Base de datos | MySQL |

## Cómo ejecutarlo

1. **Base de datos:** crea la base `omarn_voluntariado` e importa `database/omarn_voluntariado.sql` (solo estructura, roles y catálogo de jornadas).
2. **Backend:**
   ```bash
   cd backend
   pip install -r requirements.txt
   cp .env.example .env   # y llena tus valores
   python app.py
   ```
   Las variables de `.env` deben estar cargadas en el entorno (por ejemplo con `python-dotenv` o exportándolas antes de ejecutar).
3. **Frontend:**
   ```bash
   cd frontend
   npm install
   cp .env.example .env
   npm start
   ```

## Autor

Bryan Castillo
