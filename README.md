# Mi primer proyecto Django (Notas)

Proyecto súper simple en Django:
- Lista de notas
- Crear notas
- SQLite por defecto

## Setup
```bash
python -m venv venv
# activar venv...
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
