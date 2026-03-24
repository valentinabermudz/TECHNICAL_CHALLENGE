# Reporte de Limpieza y Deduplicación

- Total de episodios en el archivo original: 15
- Total de episodios después de la limpieza y deduplicación: 8
- Episodios descartados por falta de información: 2
- Episodios corregidos por datos faltantes o inválidos: 8
- Episodios duplicados detectados: 5

## Detalles de las Estadísticas
- **Total de episodios en el archivo original**: Número total de episodios leídos del archivo CSV antes de cualquier procesamiento.
- **Total de episodios después de la limpieza y deduplicación**: Número total de episodios que se mantienen después de aplicar las funciones de limpieza y deduplicación.
- **Episodios descartados por falta de información**: Número de episodios que fueron eliminados porque no tenían información suficiente para ser considerados válidos (por ejemplo, sin nombre de serie).
- **Episodios corregidos por datos faltantes o inválidos**: Número de episodios que fueron modificados para corregir datos faltantes o inválidos (por ejemplo, asignar 'Unknown' a fechas no válidas).
- **Episodios duplicados detectados**: Número de episodios que fueron identificados como duplicados durante el proceso de deduplicación, independientemente de si fueron eliminados o conservados.

## Estrategia de deduplicación
La deduplicación se basa en generar claves únicas para cada episodio utilizando el nombre de la serie, número de temporada, número de episodio y título.
En caso de encontrar episodios con las mismas claves, se evalúa cuál es el 'mejor' episodio basándose en la calidad de los datos (fecha de emisión, título del episodio y número de temporada/episodio).
El episodio con la mejor calidad de datos se conserva, mientras que el otro se considera un duplicado y se descarta.
