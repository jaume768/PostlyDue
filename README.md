# PostlyDue

Base de desarrollo dockerizada con Vue 3 + Vite, Django, PostgreSQL, Redis, Celery y Caddy.

## Arquitectura

```
Navegador → localhost:80 (Caddy)
                ├── /api/*  → Django (backend:8000)
                └── /*      → Vue dev server (frontend:5173)
```

| Servicio   | Tecnología         | Puerto interno | Función                        |
|------------|--------------------|----------------|--------------------------------|
| **caddy**  | Caddy 2            | 80             | Reverse proxy                  |
| **frontend** | Vue 3 + Vite     | 5173           | SPA con hot reload             |
| **backend**  | Django 5.1       | 8000           | API con autoreload             |
| **db**       | PostgreSQL 16    | 5432           | Base de datos                  |
| **redis**    | Redis 7          | 6379           | Broker de Celery               |
| **celery**   | Celery 5         | —              | Worker para tareas asíncronas  |

## Requisitos

- Docker y Docker Compose

## Arranque rápido

```bash
# 1. Copiar variables de entorno
cp .env.example .env

# 2. Construir y levantar
docker compose up --build

# 3. Aplicar migraciones (en otra terminal)
docker compose exec backend python manage.py migrate
```

Abre [http://localhost](http://localhost) en tu navegador.

## Endpoints disponibles

| URL                          | Qué es                         |
|------------------------------|--------------------------------|
| `http://localhost`           | Frontend Vue                   |
| `http://localhost/api/health/` | Healthcheck del backend      |

## Desarrollo

- **Frontend**: edita archivos en `frontend/src/` → Vite aplica hot reload automáticamente.
- **Backend**: edita archivos en `backend/` → Django aplica autoreload automáticamente.
- **Celery**: el worker usa el mismo código del backend. Para que recoja cambios, reinícialo con `docker compose restart celery`.
- Los cambios en frontend y backend se reflejan sin reiniciar contenedores.

## Comandos útiles

```bash
# Ver logs de un servicio
docker compose logs -f backend

# Entrar al contenedor de backend
docker compose exec backend bash

# Crear una app Django nueva
docker compose exec backend python manage.py startapp nombre_app

# Parar todo
docker compose down

# Reiniciar Celery worker (para recoger cambios)
docker compose restart celery

# Parar todo y borrar volúmenes (resetea la DB)
docker compose down -v
```

## Estructura del proyecto

```
PostlyDue/
├── docker-compose.yml          # Orquestación de servicios
├── Caddyfile                   # Configuración del reverse proxy
├── .env.example                # Variables de entorno (copiar a .env)
├── .gitignore
├── README.md
├── frontend/
│   ├── Dockerfile
│   ├── package.json
│   ├── vite.config.js
│   ├── index.html
│   └── src/
│       ├── main.js             # Punto de entrada Vue
│       ├── App.vue             # Componente raíz
│       ├── router/index.js     # Rutas de la SPA
│       ├── views/HomeView.vue  # Vista inicial
│       ├── components/         # Componentes reutilizables
│       └── services/api.js     # Cliente HTTP para el backend
└── backend/
    ├── Dockerfile
    ├── requirements.txt
    ├── manage.py
    └── postlydue/
        ├── settings.py         # Configuración Django
        ├── celery.py           # Configuración Celery
        ├── urls.py             # Rutas principales
        ├── wsgi.py
        └── core/
            ├── urls.py         # Rutas de la app core
            └── views.py        # Healthcheck endpoint
```
