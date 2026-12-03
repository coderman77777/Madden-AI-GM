from utils.sigmoid import sigmoid
from roster_calc import get_team_overall, get_all_teams_overall, positional_breakdown, get_positional_group, player_value_score, score_positonal_value

def create_strategy(urgency: int, rank: int, ovr: int, team_id: int, players_by_team: dict):
    if urgency == 70 and sigmoid(rank) > .50:
        
        print("URGENCY LOW")
        roster = positional_breakdown(players_by_team[team_id])
        evaluated_positions = []
        all_players = []
        for position, players in roster.items():
            
            print(f"\nEvaluating {position} room")
            group_values = []
            for player in players:
                overall = player['POVR']
                age = player['PAGE']
                first_name = player['PFNA']
                last_name = player['PLNA']
                score = player_value_score(int(overall), int(age))
                player["score"] = score
                player["position"] = position
                group_values.append(score)
                all_players.append(player)
                position_group = {"position": f"{position}", "overall": f"{overall}"}
                print(f"{first_name} {last_name} {age}yrs {overall}ovr value: {score}")
            group_score = score_positonal_value(group_values)
            sorted_players = sorted(players, key=lambda p: p["score"], reverse = True)
            evaluated_positions.append({
                "position": position,
                "room_score": group_score,
                "players": sorted_players
            })

        evaluated_positions.sort(key=lambda room: room["room_score"], reverse=True)
        all_players.sort(key=lambda p: p["score"], reverse=True)

        for room in evaluated_positions:
            print(f"\n=== {room["position"]} Room (Value: {room["room_score"]}) ===")
            for p in room["players"]:
                 print(f"{p['score']} {p['POVR']} -  {p['PFNA']} {p['PLNA']}")

        for i, p in enumerate(all_players, start=1):
            print(f"{i}. [{p['position']}] {p['PFNA']} {p['PLNA']} - Value: {p['score']} ({p['POVR']}) OVR, {p['PAGE']}")

        # TODO:
        # Clean up what is printed (it prints basically the same thing twice)
        # CALC which side of the ball is better
            # Defense
            # Offense
        # Get all team's roster calcs
        # Get all team's needed positions bottom 5 positions
        # Generate untouchables
        # Generate plans
        # Generate Trades
        # Consider coaching staff strengths

        




        # # Check QB OVR
        # qbs = get_positional_group('QB', positional_breakdown(players_by_team[team_id]))
        # print('Evaluating QB Room...')
        # for qb in qbs or []:
        #     overall = qb['POVR']
        #     age = qb['PAGE']
        #     first_name = qb['PFNA']
        #     last_name = qb['PLNA']
        #     print(f"{first_name} {last_name} {age}yrs {overall}ovr value: {player_value_score(int(overall), int(age))}")

    
