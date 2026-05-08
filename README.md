# API de Gestión de Empleados con FastAPI y OOP

API REST para administrar empleados y gerentes, construida con FastAPI
y aplicando Programación Orientada a Objetos (herencia, encapsulación,
polimorfismo). Desarrollado como proyecto integrador del curso de Python avanzado.

## Características
- CRUD de empleados y gerentes con aumento salarial
- Lógica de negocio encapsulada en clases (OOP)
- Validación estricta de tipos de empleado
- Documentación automática con Swagger UI
- Preparado para entornos virtuales y despliegue

## Instalación
git clone <url-de-tu-repositorio>
cd nombre-del-proyecto
python -m venv venv
source venv/bin/activate  # o venv\Scripts\activate en Windows
pip install -r requirements.txt

## Uso
uvicorn main:app --reload

## Endpoints
| Método | Ruta | Descripción |
|--------|------|-------------|
| POST | /empleados | Crear empleado o gerente |
| GET | /empleados | Obtener todos |
| GET | /empleados/{id} | Obtener uno por ID |
| PUT | /empleados/{id}/aumento | Aplicar aumento salarial |

## Documentación
Con el servidor corriendo entra a:
http://127.0.0.1:8000/docs