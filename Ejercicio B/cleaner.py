from utils import parse_date, parse_int, is_missing

def clean_episode(episode):
    """Limpia y normaliza los datos de un episodio.
    Devuelve un episodio limpio si es valido, o None si debe ser descartado
    """

    # Si el nombre de la serie es faltante, descartamos el episodio
    series = (episode.get("SeriesName") or "").strip()
    if not series:
        return None
    
    season = parse_int(episode.get("SeasonNumber"))
    episode_num = parse_int(episode.get("EpisodeNumber"))

    # Si el titulo del episodio es faltante, lo marcamos como 'Untitled Episode'
    raw_title = (episode.get("EpisodeTitle") or "").strip()
    title_missing = not raw_title
    title = raw_title if raw_title else "Untitled Episode"
    
    # Si la fecha de emisión es inválida, la marcamos como 'Unknown'
    air_date = parse_date(episode.get("AirDate"))

    # Si el número de episodio, el titulo del episodio y la fecha de emisión son faltantes, descartamos el episodio
    if is_missing(episode_num) and title_missing and is_missing(air_date):
        return None
    
    return {
        "SeriesName": series,
        "SeasonNumber": season,
        "EpisodeNumber": episode_num,
        "EpisodeTitle": title,
        "AirDate": air_date,
    }