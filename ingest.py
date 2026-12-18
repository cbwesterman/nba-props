from nba_api.stats.endpoints import leaguegamelog
import pandas as pd


def fetch_season(season):
    """Pulls every player-game row for one regular season from NBA.com"""

    log = leaguegamelog.LeagueGameLog(season=season, player_or_team_abbreviation="P")
    df = log.get_data_frames()[0]

    return df


def build_games(df, season):
    """One row per game: game_id, game_date, season, home_team, away_team."""

    home_rows = df[df["MATCHUP"].str.contains("vs.", regex=False)]
    games = home_rows.drop_duplicates(subset="GAME_ID").copy()

    parts = games["MATCHUP"].str.split(" vs. ")
    games["home_team"] = parts.str[0]
    games["away_team"] = parts.str[1]
    games["season"] = season

    games = games[["GAME_ID", "GAME_DATE", "season", "home_team", "away_team"]]
    games = games.rename(columns={"GAME_ID": "game_id", "GAME_DATE": "game_date"})

    return games


def build_players(df):
    """One row per player: player_id, player_name."""
    # next step


def build_player_game_stats(df):
    """One row per player per game, matching the player_game_stats table."""
    # next step


if __name__ == "__main__":
    season = "2024-25"
    df = fetch_season(season)
    # TODO: 5 neutral-site games (both MATCHUPs use "@") are dropped by the "vs." filter. Decide: drop, pick home, or neutral_site flag.
    games = build_games(df, season)