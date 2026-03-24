from utils import normalize_text

def get_keys(episode):
    """Genera un conjunto de claves únicas para un episodio basado en su nombre de serie,
    número de temporada,  número de episodio y título."""

    series = normalize_text(episode["SeriesName"])
    season_num = episode["SeasonNumber"]
    episode_num = episode["EpisodeNumber"]
    title = normalize_text(episode["EpisodeTitle"])

    keys = [(series, season_num, episode_num)]
    
    if season_num == 0:
        keys.append((series, 0, episode_num, title))
    if episode_num == 0:
        keys.append((series, season_num, 0, title))

    return keys


def best_episode(ep1, ep2):
    def get_quality_score(ep):
        return (
            ep["AirDate"] != "Unknown",
            ep["EpisodeTitle"] != "Untitled Episode",
            ep["SeasonNumber"] > 0 and ep["EpisodeNumber"] > 0
        )

    if get_quality_score(ep2) > get_quality_score(ep1):
        return ep2
    return ep1


def deduplicate(episodes):
    """Deduplica una lista de episodios, manteniendo 'mejor' episodio en caso de duplicados."""
    key_to_id = {}
    id_to_ep  = {}
    next_id = 0
    duplicates = 0

    for episode in episodes:
        keys = get_keys(episode)
        
        existing_id = None
        for key in keys:
            if key in key_to_id:
                existing_id = key_to_id[key]
                break
        
        if existing_id is not None:
            id_to_ep[existing_id] = best_episode(id_to_ep[existing_id], episode)
            duplicates += 1

            for key in keys:
                key_to_id[key] = existing_id
                
        else:
            ep_id = next_id
            next_id += 1
            id_to_ep[ep_id] = episode
            for key in keys:
                key_to_id[key] = ep_id

    final = list(id_to_ep.values())
    return final, {"duplicates": duplicates, "finals": len(final)}