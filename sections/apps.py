"""
Pages for apps published by me, e.g. privacy policies required by app stores.

Every directory in data/apps/ is an app. A privacy.md inside it is served at /<app>/privacy/.
These URLs are entered in app store listings, so keep them stable.
"""

from flask import Blueprint, render_template, abort
from markdown import markdown
from markupsafe import Markup

import env

bp = Blueprint("apps", __name__, template_folder="templates")

APPS_PATH = env.DATA_PATH / "apps"

apps = [
    dirname.name
    for dirname in sorted(APPS_PATH.iterdir())
    if dirname.is_dir() and (dirname / "privacy.md").is_file()
]


def privacy_policy(app_name):
    path = APPS_PATH / app_name / "privacy.md"
    if not path.is_file():
        abort(404)
    text = path.read_text(encoding="utf-8")
    content = markdown(
        text,
        extensions=[
            "markdown.extensions.extra",
            # Gives headings ids, so the policy can link to its language sections
            "markdown.extensions.toc",
        ],
    )
    title = text.partition("\n")[0].lstrip("# ").strip()
    return render_template(
        "apps/privacy.html", page_title=title, content=Markup(content)
    )


# One rule per app, without URL arguments or defaults: Frozen-Flask then builds them on its own,
# even though no page links to them.
def make_privacy_view(app_name):
    def view():
        return privacy_policy(app_name)

    return view


for app_name in apps:
    bp.add_url_rule(
        f"/{app_name}/privacy/",
        f"{app_name}_privacy",
        make_privacy_view(app_name),
    )
