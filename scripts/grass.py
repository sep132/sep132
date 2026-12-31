"""Draw the GitHub contribution calendar as monochrome SVGs (light and dark)."""
import json
import os
import sys
import urllib.request

LEVELS = ["NONE", "FIRST_QUARTILE", "SECOND_QUARTILE", "THIRD_QUARTILE", "FOURTH_QUARTILE"]
THEMES = {
    "grass.svg": ["#ebedf0", "#c6cbd1", "#959da5", "#586069", "#1f2328"],
    "grass-dark.svg": ["#161b22", "#30363d", "#6e7681", "#b1bac4", "#f0f6fc"],
}
QUERY = """query($login: String!) { user(login: $login) { contributionsCollection {
  contributionCalendar { weeks { contributionDays { weekday contributionLevel } } } } } }"""


def fetch(login, token):
    request = urllib.request.Request(
        "https://api.github.com/graphql",
        data=json.dumps({"query": QUERY, "variables": {"login": login}}).encode(),
        headers={"Authorization": f"Bearer {token}", "User-Agent": "profile-grass"},
    )
    with urllib.request.urlopen(request, timeout=30) as response:
        result = json.load(response)
    if result.get("errors"):
        sys.exit(f"GitHub API error: {result['errors']}")
    return result["data"]["user"]["contributionsCollection"]["contributionCalendar"]["weeks"]


def draw(weeks, colors, cell=10, step=13):
    rects = "".join(
        f'<rect x="{x * step}" y="{day["weekday"] * step}" width="{cell}" height="{cell}" rx="2" '
        f'fill="{colors[LEVELS.index(day["contributionLevel"])]}"/>'
        for x, week in enumerate(weeks)
        for day in week["contributionDays"]
    )
    width, height = len(weeks) * step - 3, 7 * step - 3
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" '
        f'viewBox="0 0 {width} {height}"><title>Contributions</title>{rects}</svg>\n'
    )


if __name__ == "__main__":
    calendar = fetch(os.environ["LOGIN"], os.environ["GITHUB_TOKEN"])
    for name, palette in THEMES.items():
        with open(name, "w") as file:
            file.write(draw(calendar, palette))
