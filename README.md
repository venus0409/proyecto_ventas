# Análisis de ventas con Python

Programa que lee `ventas.csv` con `csv.DictReader`, muestra los registros con
PrettyTable y calcula estadísticas sin Pandas ni NumPy.

## Ejecución

```bash
pip install virtualenv
virtualenv venv
source venv/bin/activate        # Windows: venv\Scripts\activate
pip install -r requirements.txt
python ventas.py
```

## Archivos
- `ventas.py`: código fuente
- `ventas.csv`: datos de prueba (1000 registros)
- `requirements.txt`: dependencias
