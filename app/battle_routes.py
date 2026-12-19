from fastapi import APIRouter, Request, HTTPException
from fastapi.responses import FileResponse
from .admin_routes import authorized
from .chapters.store import connection
from .battles import PROFILES, SLOTS, Story, stored, save, DATA

router = APIRouter(prefix="/api/admin/battles")


@router.get("")
def read(request: Request):
    authorized(request)
    from .main import DB

    with connection(DB) as c:
        return dict(
            profiles=PROFILES,
            slots=list(SLOTS),
            stories=stored(c),
            active=c.execute("SELECT count(*) FROM battle_roster").fetchone()[0],
            audio=[
                dict(r)
                for r in c.execute(
                    "SELECT rowid,story_id,engine,voice,status FROM battle_audio"
                )
            ],
        )


def write(request, records, manual):
    authorized(request, True)
    from .main import DB

    with connection(DB) as c:
        c.execute("BEGIN IMMEDIATE")
        try:
            return dict(warnings=save(c, records, manual))
        except ValueError as e:
            raise HTTPException(409, str(e)) from e


@router.post("")
def upload(request: Request, records: list[Story]):
    return write(request, records, False)


@router.put("")
def edit(request: Request, record: Story):
    return write(request, [record], True)


@router.get("/audio/{key}")
def preview(request: Request, key: int):
    authorized(request)
    from .main import DB

    with connection(DB) as c:
        row = c.execute(
            "SELECT path FROM battle_audio WHERE rowid=? AND status='ready'", (key,)
        ).fetchone()
    if row and row[0]:
        root = (DATA / "battle_audio").resolve()
        path = (root / row[0]).resolve()
        if (
            path.is_relative_to(root)
            and path.is_file()
            and path.suffix.lower() in (".wav", ".mp3", ".ogg", ".m4a")
        ):
            return FileResponse(path, headers={"Cache-Control": "no-store"})
    raise HTTPException(404, "Narration unavailable")
