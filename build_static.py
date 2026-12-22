from pathlib import Path
import shutil

from app import app


ROOT = Path(__file__).resolve().parent
OUTPUT = ROOT / "dist"
PAGES = {
    "/": "index.html",
    "/about": "about.html",
    "/housing": "housing.html",
    "/meals": "meals.html",
    "/alternate": "alternate.html",
    "/blue": "blue.html",
}
ROOT_FILES = ("/robots.txt", "/sitemap.xml")


def main():
    OUTPUT.mkdir(exist_ok=True)
    client = app.test_client()

    for route, output_path in PAGES.items():
        response = client.get(route)
        if response.status_code != 200:
            raise RuntimeError(
                f"Could not render {route}: HTTP {response.status_code}"
            )
        destination = OUTPUT / output_path
        destination.parent.mkdir(parents=True, exist_ok=True)
        destination.write_bytes(response.data)

    for route in ROOT_FILES:
        response = client.get(route)
        if response.status_code != 200:
            raise RuntimeError(
                f"Could not generate {route}: HTTP {response.status_code}"
            )
        (OUTPUT / route.lstrip("/")).write_bytes(response.data)

    shutil.copytree(ROOT / "static", OUTPUT / "static", dirs_exist_ok=True)
    print(f"Built {len(PAGES)} pages in {OUTPUT}")


if __name__ == "__main__":
    main()
