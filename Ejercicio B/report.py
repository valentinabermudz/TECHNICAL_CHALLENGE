def generate_report(total_input,
                    total_output,
                    discarded,
                    corrected,
                    duplicates,
                    file_path="report.md"):
    
    """Genera un informe con las estadísticas."""
    with open(file_path, "w", encoding="utf-8") as f:
        f.write("# Reporte de Limpieza y Deduplicación\n\n")
        f.write(f"- Total de episodios en el archivo original: {total_input}\n")
        f.write(f"- Total de episodios después de la limpieza y deduplicación: {total_output}\n")
        f.write(f"- Episodios descartados por falta de información: {discarded}\n")
        f.write(f"- Episodios corregidos por datos faltantes o inválidos: {corrected}\n")
        f.write(f"- Episodios duplicados detectados: {duplicates}\n")

        f.write("\n## Detalles de las Estadísticas\n")
        f.write("- **Total de episodios en el archivo original**: Número total de episodios leídos del archivo CSV antes de cualquier procesamiento.\n")
        f.write("- **Total de episodios después de la limpieza y deduplicación**: Número total de episodios que se mantienen después de aplicar las funciones de limpieza y deduplicación.\n")
        f.write("- **Episodios descartados por falta de información**: Número de episodios que fueron eliminados porque no tenían información suficiente para ser considerados válidos (por ejemplo, sin nombre de serie).\n")
        f.write("- **Episodios corregidos por datos faltantes o inválidos**: Número de episodios que fueron modificados para corregir datos faltantes o inválidos (por ejemplo, asignar 'Unknown' a fechas no válidas).\n")
        f.write("- **Episodios duplicados detectados**: Número de episodios que fueron identificados como duplicados durante el proceso de deduplicación, independientemente de si fueron eliminados o conservados.\n")

        f.write("\n## Estrategia de deduplicación\n")
        f.write("La deduplicación se basa en generar claves únicas para cada episodio utilizando el nombre de la serie, número de temporada, número de episodio y título.\n")
        f.write("En caso de encontrar episodios con las mismas claves, se evalúa cuál es el 'mejor' episodio basándose en la calidad de los datos (fecha de emisión, título del episodio y número de temporada/episodio).\n")
        f.write("El episodio con la mejor calidad de datos se conserva, mientras que el otro se considera un duplicado y se descarta.\n")
        