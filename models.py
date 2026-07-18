from pydantic import BaseModel

class BeatmapSet(BaseModel):
    beatmapset_id: int
    title: str
    artist: str
    cover_hash: str