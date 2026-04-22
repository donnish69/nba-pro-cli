import sys
from model import (
    get_teams_list,
    get_players_by_team,
    analyze_player_by_name,
    hot_streak_report,
    find_player_fuzzy
)


def main():

    args = sys.argv

    if len(args) < 2:
        print("\nUsage:")
        print("nba teams")
        print('nba players "Lakers"')
        print('nba analyze "LeBron James" 18 30 10')
        print("nba hot curry")
        return


    command = args[1].lower()


    # -------------------------
    # LIST TEAMS
    # -------------------------
    if command == "teams":
        teams = get_teams_list()

        print("\n🏀 NBA TEAMS\n")
        for i, t in enumerate(teams):
            print(f"{i+1}. {t['full_name']}")


    # -------------------------
    # PLAYERS BY TEAM
    # -------------------------
    elif command == "players":

        team_name = args[2]

        players = get_players_by_team(team_name)

        print(f"\n👥 Players in {team_name}\n")

        for p in players:
            print(p["PLAYER"])


    # -------------------------
    # ANALYSIS
    # -------------------------
    elif command == "analyze":

        player_name = args[2]
        min_line = int(args[3])
        max_line = int(args[4])
        games = int(args[5])

        result = analyze_player_by_name(
            player_name,
            min_line,
            max_line,
            games
        )

        print("\n📊 PLAYER ANALYSIS\n")

        print("Player:", result["name"])
        print("Average:", result["avg"])
        print("STD:", result["std"], "→", result["risk"])
        print("Trend:", result["trend"])

        print("\n📈 LINE ANALYSIS")

        for r in result["lines"]:
            print(f"{r['line']} → Over {r['over']}% | Under {r['under']}%")


        print("\n🔥 SAFEST PICK:")
        print(result["best_pick"])


    # -------------------------
    # HOT STREAK
    # -------------------------
    elif command == "hot":

        player_name = args[2]

        report = hot_streak_report(player_name)

        print("\n🔥 HOT STREAK REPORT\n")
        print("Player:", report["name"])
        print("Trend:", report["trend"])
        print("Average:", report["avg"])
        print("STD:", report["std"])
        print("Last 5:", report["last5"])


if __name__ == "__main__":
    main()