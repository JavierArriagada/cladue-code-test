#!/bin/bash

# Activar el ambiente virtual
source /opt/venv/bin/activate

# Instalar/actualizar dependencias si es necesario
if [ -f requirements.txt ]; then
    echo "Verificando dependencias..."
    pip install -q --no-cache-dir -r requirements.txt
fi

# Ejecutar la aplicación
exec python app.py
