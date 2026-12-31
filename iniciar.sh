#!/data/data/com.termux/files/usr/bin/bash

SCRIPT="bot.py"

while true; do
    echo "[$(date '+%H:%M:%S')] Iniciando $SCRIPT..."
    python "$SCRIPT"
    
    CODIGO_SALIDA=$?
    
    if [ $CODIGO_SALIDA -eq 0 ]; then
        echo "El script terminó correctamente."
        break
    fi
    
    echo "[$(date '+%H:%M:%S')] Error detectado (código $CODIGO_SALIDA). Reiniciando en 10s..."
    sleep 10
done
