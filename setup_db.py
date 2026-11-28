import duckdb

con = duckdb.connect("nba.duckdb")

con.execute("""
CREATE TABLE IF NOT EXISTS player_game_stats (
    player_id VARCHAR,
    game_id   VARCHAR,
    game_date DATE,
    minutes   DOUBLE,
    pts       INTEGER,
    reb       INTEGER,
    ast       INTEGER,
    PRIMARY KEY (player_id, game_id)
);
""")

print(con.execute("SELECT * FROM player_game_stats").fetchall())