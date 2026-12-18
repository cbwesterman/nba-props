from nba_api.stats.endpoints import leaguegamelog
import pandas as pd

log = leaguegamelog.LeagueGameLog(season="2024-25", player_or_team_abbreviation="P")
df = log.get_data_frames()[0]

print(df.columns.to_list())