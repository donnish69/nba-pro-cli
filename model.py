import numpy as np
from nba_api.stats.static import teams, players
from nba_api.stats.endpoints import playergamelog
from scipy.stats import norm


# -------------------------
# TEAMS
# -------------------------
def get_teams_list():
    return teams.get_teams()


# -------------------------
# FIND PLAYER
# -------------------------
def find_player_fuzzy(name):

    all_players = players.get_players()

    name = name.lower()

    for p in all_players:
        if name in p["full_name"].lower():
            return p

    return None


# -------------------------
# GET PLAYERS BY TEAM
# -------------------------
def get_players_by_team(team_name):

    team_list = teams.get_teams()

    team = None

    for t in team_list:
        if team_name.lower() in t["full_name"].lower():
            team = t
            break

    from nba_api.stats.endpoints import commonteamroster

    roster = commonteamroster.CommonTeamRoster(team["id"])
    df = roster.get_data_frames()[0]

    return df.to_dict("records")


# -------------------------
# HOT STREAK
# -------------------------
def hot_streak_report(player_name):

    player = find_player_fuzzy(player_name)

    gamelog = playergamelog.PlayerGameLog(
        player_id=player["id"],
        season="2023-24"
    )

    df = gamelog.get_data_frames()[0]

    points = df["PTS"].head(10)

    avg = np.mean(points)
    std = np.std(points)

    last5 = points.head(5).values

    if np.mean(last5) > avg:
        trend = "🔥 HOT"
    elif np.mean(last5) < avg:
        trend = "❄️ COLD"
    else:
        trend = "⚖️ NEUTRAL"

    return {
        "name": player["full_name"],
        "avg": round(avg, 2),
        "std": round(std, 2),
        "trend": trend,
        "last5": list(last5)
    }


# -------------------------
# RISK LEVEL
# -------------------------
def risk_level(std):

    if std < 4:
        return "🟢 LOW RISK"
    elif std < 7:
        return "🟡 MEDIUM RISK"
    else:
        return "🔴 HIGH RISK"


# -------------------------
# MAIN ANALYSIS
# -------------------------
def analyze_player_by_name(name, min_line, max_line, games):

    player = find_player_fuzzy(name)

    gamelog = playergamelog.PlayerGameLog(
        player_id=player["id"],
        season="2023-24"
    )

    df = gamelog.get_data_frames()[0]

    points = df["PTS"].head(games)

    avg = np.mean(points)
    std = np.std(points)

    if std == 0:
        std = 1

    risk = risk_level(std)

    # trend
    last5 = points.head(5)
    trend = "🔥 HOT" if np.mean(last5) > avg else "⚖️ NORMAL"

    lines = []
    best_pick = None
    best_prob = 0

    for line in range(min_line, max_line + 1):

        over = 1 - norm.cdf(line, avg, std)
        under = norm.cdf(line, avg, std)

        over *= 100
        under *= 100

        lines.append({
            "line": line,
            "over": round(over, 2),
            "under": round(under, 2)
        })

        if over > best_prob:
            best_prob = over
            best_pick = f"Over {line} ({round(over,2)}%)"

        if under > best_prob:
            best_prob = under
            best_pick = f"Under {line} ({round(under,2)}%)"


    return {
        "name": player["full_name"],
        "avg": round(avg, 2),
        "std": round(std, 2),
        "risk": risk,
        "trend": trend,
        "lines": lines,
        "best_pick": best_pick
    }