"""Generate profile analytics from GitHub API data; no third-party card service."""
import json
import os
from collections import Counter
from datetime import datetime, timezone
from html import escape
from pathlib import Path
from urllib.request import Request, urlopen

OUT = Path("dist")
OUT.mkdir(exist_ok=True)
PALETTE = ["#161B22", "#312E81", "#5B21B6", "#7C3AED", "#A78BFA"]


def graphql(query, variables):
    request = Request(
        "https://api.github.com/graphql",
        data=json.dumps({"query": query, "variables": variables}).encode(),
        headers={"Authorization": "Bearer " + os.environ["GITHUB_TOKEN"],
                 "Content-Type": "application/json", "User-Agent": "Midnight-Purple-Profile"},
    )
    with urlopen(request, timeout=45) as response:
        data = json.load(response)
    if data.get("errors"):
        raise RuntimeError(str(data["errors"]))
    return data["data"]["user"]


def text(x, y, size, value, color="#F8FAFC"):
    return (f'<text x="{x}" y="{y}" font-family="Arial, Helvetica, sans-serif" '
            f'font-size="{size}" fill="{color}">{escape(str(value))}</text>')


def panel(width, height, title):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" '
            f'viewBox="0 0 {width} {height}" role="img"><title>{escape(title)}</title>'
            f'<rect x="1" y="1" width="{width-2}" height="{height-2}" rx="16" '
            'fill="#0D1117" stroke="#30363D"/>'
            + text(24, 36, 21, title, "#A78BFA"))


def save(name, svg):
    for suffix in ("", "-dark"):
        (OUT / f"{name}{suffix}.svg").write_text(svg + "</svg>\n", encoding="utf-8")


def main():
    owner = os.environ["PROFILE_OWNER"]
    query = """
    query($login:String!,$cursor:String){
      user(login:$login){
        contributionsCollection{
          totalCommitContributions totalPullRequestContributions totalIssueContributions
          contributionCalendar{totalContributions weeks{contributionDays{
            date contributionCount contributionLevel
          }}}
        }
        repositories(first:100,after:$cursor,ownerAffiliations:OWNER,privacy:PUBLIC){
          totalCount pageInfo{hasNextPage endCursor}
          nodes{isFork stargazerCount languages(first:100){edges{size node{name}}}}
        }
      }
    }"""
    cursor = None
    repos = []
    while True:
        data = graphql(query, {"login": owner, "cursor": cursor})
        if not data:
            raise RuntimeError("GitHub user not found")
        repo_page = data["repositories"]
        repos.extend(repo_page["nodes"])
        if not repo_page["pageInfo"]["hasNextPage"]:
            break
        cursor = repo_page["pageInfo"]["endCursor"]
    collection = data["contributionsCollection"]
    cal = collection["contributionCalendar"]
    stamp = datetime.now(timezone.utc).strftime("%Y-%m-%d UTC")
    # Repo byte totals deliberately exclude forks, and do not measure proficiency.
    languages = Counter()
    for repo in repos:
        if not repo["isFork"]:
            for edge in repo["languages"]["edges"]:
                languages[edge["node"]["name"]] += edge["size"]
    s = panel(1200, 260, f"{owner} / GitHub Profile Overview")
    s += text(24, 68, 16, f"{cal['totalContributions']:,} visible contributions / trailing year", "#94A3B8")
    levels = {"NONE": 0, "FIRST_QUARTILE": 1, "SECOND_QUARTILE": 2,
              "THIRD_QUARTILE": 3, "FOURTH_QUARTILE": 4}
    for col, week in enumerate(cal["weeks"]):
        for day in week["contributionDays"]:
            row = (datetime.fromisoformat(day["date"]).weekday() + 1) % 7
            s += (f'<rect x="{24+col*21}" y="{90+row*18}" width="16" height="14" rx="3" '
                  f'fill="{PALETTE[levels[day["contributionLevel"]]]}">'
                  f'<title>{day["date"]}: {day["contributionCount"]}</title></rect>')
    s += text(24, 241, 14, f"GitHub contribution calendar / refreshed {stamp}", "#94A3B8")
    save("profile-overview", s)
    s = panel(600, 310, "GitHub Statistics")
    metrics = [
        ("Owned public repositories", data["repositories"]["totalCount"]),
        ("Public repository stars", sum(r["stargazerCount"] for r in repos)),
        ("Commit contributions / year", collection["totalCommitContributions"]),
        ("Pull requests / year", collection["totalPullRequestContributions"]),
        ("Issues / year", collection["totalIssueContributions"]),
    ]
    for i, (label, value) in enumerate(metrics):
        s += text(24, 82+i*40, 18, label, "#94A3B8")
        s += text(490, 82+i*40, 23, f"{value:,}")
    s += text(24, 292, 13, f"GitHub API / {stamp}", "#94A3B8")
    save("github-statistics", s)
    s = panel(600, 310, "Most Used Languages")
    total = sum(languages.values())
    if not total:
        raise RuntimeError("No language bytes returned")
    for i, (name, size) in enumerate(languages.most_common(5)):
        y = 77+i*39
        percent = 100 * size / total
        s += text(24, y, 17, name)
        s += text(490, y, 17, f"{percent:.1f}%", "#94A3B8")
        s += f'<rect x="170" y="{y-11}" width="{max(1, percent*2.9):.1f}" height="10" rx="4" fill="#7C3AED"/>'
    s += text(24, 292, 13, "Owned public non-fork repositories / bytes / top five", "#94A3B8")
    save("most-used-languages", s)
    weeks = [sum(day["contributionCount"] for day in w["contributionDays"]) for w in cal["weeks"]]
    maximum = max(weeks, default=1) or 1
    s = panel(1200, 230, "Contribution Activity / Weekly Totals")
    for i, count in enumerate(weeks):
        height = max(1, count / maximum * 125)
        s += (f'<rect x="{24+i*21}" y="{185-height:.1f}" width="15" height="{height:.1f}" '
              f'rx="3" fill="#7C3AED"><title>Week of {cal["weeks"][i]["contributionDays"][0]["date"]}: '
              f'{count} contributions</title></rect>')
    s += text(24, 213, 14, f"Trailing year / busiest week: {maximum:,} contributions / {stamp}", "#94A3B8")
    save("contribution-activity", s)


if __name__ == "__main__":
    main()
