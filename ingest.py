from nba_api.stats.endpoints import leaguegamelog
import pandas as pd


def fetch_season(season):
    """Pulls every player-game row for one regular season from NBA.com"""

    log = leaguegamelog.LeagueGameLog(season=season, player_or_team_abbreviation="P")
    df = log.get_data_frames()[0]

    return df


def build_games(df, season):
    """One row per game: game_id, game_date, season, home_team, away_team, neutral_site."""

    home_rows = df[df["MATCHUP"].str.contains("vs.", regex=False)]
    normal_games = home_rows.drop_duplicates(subset="GAME_ID").copy()

    parts = normal_games["MATCHUP"].str.split(" vs. ")
    normal_games["home_team"] = parts.str[0]
    normal_games["away_team"] = parts.str[1]
    normal_games["neutral_site"] = False

    neutral_rows = df[~df["GAME_ID"].isin(normal_games["GAME_ID"])]
    neutral_games = neutral_rows.drop_duplicates(subset="GAME_ID").copy()

    parts = neutral_games["MATCHUP"].str.split(" @ ")
    neutral_games["away_team"] = parts.str[0]
    neutral_games["home_team"] = parts.str[1]
    neutral_games["neutral_site"] = True

    games = pd.concat([normal_games, neutral_games], ignore_index=True)

    games["season"] = season
    games = games[["GAME_ID", "GAME_DATE", "season", "home_team", "away_team", "neutral_site"]]
    games = games.rename(columns={"GAME_ID": "game_id", "GAME_DATE": "game_date"})

    return games


def build_players(df):
    """One row per player: player_id, player_name."""

    players = df.drop_duplicates(subset="PLAYER_ID")
    players = players[["PLAYER_ID", "PLAYER_NAME"]]
    players = players.rename(columns={"PLAYER_ID": "player_id", "PLAYER_NAME": "player_name"})

    return players


def build_player_game_stats(df):
    """One row per player per game, matching the player_game_stats table."""
    # next step


if __name__ == "__main__":
    season = "2024-25"
    df = fetch_season(season)
    games = build_games(df, season)
    players = build_players(df)
    print(players.shape)
    print(players["player_id"].is_unique)
    print(players.columns.tolist())