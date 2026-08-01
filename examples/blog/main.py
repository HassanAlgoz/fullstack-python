from starlette.applications import Starlette
from starlette.routing import Mount
from starlette.staticfiles import StaticFiles

app = Starlette(
    debug=True,
    routes=[
        Mount("/", app=StaticFiles(directory="site", html=True), name="site"),
    ],
)
