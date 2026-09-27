import os
from flask import Flask, abort, render_template
from services.market_service import MarketService
from services.role_service import RoleService
from services.bundle_service import BundleService
from services.app_url_service import AppUrlService
from services.docs_link_service import DocsLinkService
from services.slide_service import SlideService
from utils.base_config_loader import BaseConfigLoader
from utils.background_helper import get_background
from utils.headline_extractor import extract_first_headline
from services.color_scheme_service import ColorSchemeService

app = Flask(__name__)

# Configuration paths
CONFIG_PATH = "config.yml"
MARKETS_PATH = "content/analysis/market"
ROLES_PATH = "/source/roles"
BUNDLES_PATH = "/source/inventories/bundles"

# Initialize Services
config = BaseConfigLoader(CONFIG_PATH)
audiences = config.get("audiences")
market_service = MarketService(MARKETS_PATH)
role_service = RoleService(ROLES_PATH)
bundle_service = BundleService(BUNDLES_PATH)
app_url_service = AppUrlService(CONFIG_PATH)
docs_link_service = DocsLinkService(CONFIG_PATH)
slide_service = SlideService()
color_scheme_service = ColorSchemeService(
    base_color=app_url_service.get("base_color"),
    output_path="static/css/color.css"
)
color_scheme_service.generate_color_scheme()

@app.template_global()
def background(file_path):
    return get_background(app.template_folder, file_path)

@app.context_processor
def inject_markets():
    """Inject markets into all templates."""
    return dict(markets=market_service.load_all_markets())

@app.template_global()
def headlines(files):
    return [
        {"id": section_id, "headline": headline}
        for file in files
        for section_id, headline in [extract_first_headline(os.path.join(app.template_folder, file))]
        if headline
    ]

@app.template_global()
def app_url(application_id):
    """Generate application URL."""
    return app_url_service.generate_url(application_id)


@app.template_global()
def docs_link(source_path):
    """Generate documentation link."""
    return docs_link_service.generate_link(source_path)


@app.template_global()
def roles(prefix=None, required_tags=None):
    """Return roles filtered by prefix and tags."""
    return role_service.list_roles_with_meta(prefix=prefix, required_tags=required_tags)


@app.template_global()
def bundles(kind):
    """Return inventory bundles of one kind."""
    return bundle_service.list_bundles(kind)


@app.before_request
def register_slide_extractor():
    """Register extract_slide globally in Jinja2 environment."""
    app.jinja_env.globals['extract_slide'] = slide_service.extract_content


@app.route('/')
def index():
    """Render the audience selection."""
    return render_template('index.html.j2', audiences=audiences)


@app.route('/<audience_id>')
def presentation(audience_id):
    """Render the presentation for one audience."""
    if audience_id not in audiences:
        abort(404)
    audience = audiences[audience_id]
    return render_template(
        'presentation.html.j2',
        audience=audience,
        slides=[f"slides/{name}.html.j2" for name in audience["slides"]],
        email=config.get("contact_email"),
    )


if __name__ == "__main__":
    # Read host, port and debug from environment (with sensible defaults)
    host = os.getenv("FLASK_HOST", "0.0.0.0")
    port = int(os.getenv("FLASK_PORT", 5000))
    debug = os.getenv("FLASK_DEBUG", "False").lower() in ("1", "true", "yes")

    app.run(host=host, port=port, debug=debug)