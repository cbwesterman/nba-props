import duckdb

con = duckdb.connect("nba.duckdb")

con.execute("""
CREATE TABLE IF NOT EXISTS players (
    player_id VARCHAR,
    player_name VARCHAR,
    position VARCHAR,
    PRIMARY KEY (player_id)
);
""")

con.execute("""
CREATE TABLE IF NOT EXISTS games (
    game_id VARCHAR,
    game_date DATE,
    season VARCHAR,
    home_team VARCHAR,
    away_team VARCHAR,
    neutral_site BOOLEAN,
    PRIMARY KEY (game_id)
);
""")

con.execute("""
CREATE TABLE IF NOT EXISTS player_game_stats (
    player_id VARCHAR,
    game_id VARCHAR,
    team VARCHAR,
    minutes DOUBLE,
    pts INTEGER,
    reb INTEGER,
    ast INTEGER,
    threes INTEGER,
    PRIMARY KEY (player_id, game_id)
);
""")

print(con.execute("SHOW TABLES").fetchall())