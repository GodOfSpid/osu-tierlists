from fastapi import FastAPI
from fastapi.responses import FileResponse
from fastapi import HTTPException
from fastapi.middleware.cors import CORSMiddleware

from models import BeatmapSet
from scanner import *

app = FastAPI()
app.add_middleware(CORSMiddleware, allow_origins=["*"])

@app.get("/api/maps")
async def get_maps():
    return get_all_maps()

@app.get("/api/covers/{cover_hash}")
async def get_cover(cover_hash: str):
    cover_path = get_cover_path(cover_hash)
    if cover_path is not None:
        return FileResponse(cover_path, media_type='image/jpeg')
    else:
        raise HTTPException(status_code=404, detail="Cover not found")