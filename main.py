import sqlite3

from wow_profit_tracker.database import WoWProfitTracker

connection = sqlite3.connect(":memory:")

tracker = WoWProfitTracker(connection)

tracker.add_craft("Mooncloth", "Tailoring", 85000, 120000)

cursor = connection.execute("SELECT * FROM crafts")

print(cursor.fetchall())

connection.close()