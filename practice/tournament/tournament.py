def main():
    results = [       "Allegoric Alaskans;Blithering Badgers;loss",
            "Devastating Donkeys;Allegoric Alaskans;loss",
            "Courageous Californians;Blithering Badgers;draw",
            "Allegoric Alaskans;Courageous Californians;win",
    ]
    for x in tally(results):
        print(x)

def tally(rows):
    headers = ["Team                           | MP |  W |  D |  L |  P"]
    headers_split = headers[0].split("|")
    if len(rows)== 0:
        return headers
    else:
        team1 = []
        team2 = []
        game_status = []
        for x in rows:
            team1.append(x.split(";")[0])
            team2.append(x.split(";")[1])
            game_status.append(x.split(";")[2])
        game_teams = team1 + team2
        teams = list(set(game_teams))

        list_global = [(team1[i], team2[i], game_status[i]) for i in range(len(team1))]

        # MP: matchs played
        MP = {team_name:game_teams.count(team_name) for team_name in teams}

        W = dict.fromkeys(teams, 0)
        D = dict.fromkeys(teams, 0)
        L = dict.fromkeys(teams, 0)

        for x in list_global:
            # W: matchs won
            if x[2] == "win":
                W[x[0]] = W[x[0]] + 1
                L[x[1]] = L[x[1]] + 1
            # L: matchs lost
            elif x[2] == "loss":
                L[x[0]] = L[x[0]] + 1
                W[x[1]] = W[x[1]] + 1
            # W: matchs in draw
            elif x[2] == "draw":
                D[x[0]] = D[x[0]] + 1
                D[x[1]] = D[x[1]] + 1 

        # Points
        P = {x:3*W[x] + D[x] for x in teams}

        res = [(x, MP[x], W[x], D[x], L[x], P[x]) for x in teams]
        res_sorted = sorted(res, key= lambda x: (-x[-1], x[0]), reverse= False)

        full_list = []
        for x in res_sorted:
            k = f"{x[0]:<31}| {x[1]:>2} | {x[2]:>2} | {x[3]:>2} | {x[4]:>2} | {x[5]:>2}"
            full_list.append(k)
        full_list.insert(0,headers[0])

        return full_list

if __name__ == "__main__":
    main()