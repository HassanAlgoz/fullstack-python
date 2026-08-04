from pathlib import Path

from starlette.applications import Starlette
from starlette.requests import Request
from starlette.routing import Mount, Route
from starlette.staticfiles import StaticFiles
from starlette.templating import Jinja2Templates

from demos.hx_on.routes import get_routes as get_hx_on_routes
from demos.indicators.routes import get_routes as get_indicators_routes
from demos.mental_model.routes import get_routes as get_mental_model_routes
from demos.messages.routes import get_routes as get_messages_routes
from demos.methods.routes import get_routes as get_methods_routes
from demos.morph.routes import get_routes as get_morph_routes
from demos.oob.routes import get_routes as get_oob_routes
from demos.partials.routes import get_routes as get_partials_routes
from demos.polling.routes import get_routes as get_polling_routes
from demos.preserve.routes import get_routes as get_preserve_routes
from demos.search.routes import get_routes as get_search_routes
from demos.select_oob.routes import get_routes as get_select_oob_routes
from demos.sortable.routes import get_routes as get_sortable_routes
from demos.status.routes import get_routes as get_status_routes

BASE_DIR = Path(__file__).parent
templates = Jinja2Templates(directory=str(BASE_DIR))


async def homepage(request: Request):
    return templates.TemplateResponse(request, "shared/templates/home.html")


routes = [Route("/", homepage)]

for route_factory in (
    get_mental_model_routes,
    get_messages_routes,
    get_methods_routes,
    get_search_routes,
    get_polling_routes,
    get_indicators_routes,
    get_morph_routes,
    get_status_routes,
    get_sortable_routes,
    get_hx_on_routes,
    get_oob_routes,
    get_partials_routes,
    get_select_oob_routes,
    get_preserve_routes,
):
    routes.extend(route_factory(templates))

routes.append(
    Mount("/site", app=StaticFiles(directory=str(BASE_DIR / "shared" / "static")), name="site")
)

app = Starlette(debug=True, routes=routes)
