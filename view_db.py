import duckdb

con = duckdb.connect("nba.duckdb")

con.execute("CALL start_ui()")
input("UI is running. Press Enter to quit...")