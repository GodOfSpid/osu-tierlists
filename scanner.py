from pathlib import Path
from models import BeatmapSet
import json

def get_all_maps(file_path: Path = Path("mock_maps.json")) -> list[BeatmapSet]:
    with file_path.open(encoding='utf-8') as f:
        data = json.load(f)
    return [BeatmapSet(**beatmap) for beatmap in data]

def get_cover_path(cover_hash: str) -> Path | None:
    cover_path = Path.home() / 'AppData' / 'Roaming' / 'osu' / 'files' / cover_hash[0] / cover_hash[0:2] / cover_hash
    if cover_path.is_file():
        return cover_path
    return None