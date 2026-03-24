from datetime import datetime 

def normalize_text(text):
    """Normaliza el texto eliminando espacios extra y convirtiendolo a minúsculas."""
    if not text:
        return ""
    return " ".join(str(text).strip().lower().split())


def parse_int(value):
    """Convierte un valor a entero, devuelve 0 si es inválido o negativo."""
    try:
        v = int(value)
        return v if v >= 0 else 0
    except (ValueError, TypeError):
        return 0
    
    
def parse_date(value):
    """Convierte un valor a fecha, devuelve 'Unknown' si es inválido o vacío."""
    if not value or not str(value).strip():
        return "Unknown"
    
    try:
        datetime.strptime(value.strip(), "%Y-%m-%d")
        return value.strip()
    except ValueError:
        return "Unknown"
    
    
def is_missing(value):
    """Determina si un valor es considerado como faltante."""
    return value in [0, "Unknown"]