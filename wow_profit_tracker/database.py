import sqlite3

from wow_profit_tracker.models import Craft, Transaction, CraftNotFoundError

SCHEMA = """
CREATE TABLE IF NOT EXISTS crafts (
    craft_id INTEGER PRIMARY KEY,
    item_name TEXT NOT NULL,
    profession TEXT NOT NULL,
    material_cost INTEGER NOT NULL,
    expected_net_sale_value INTEGER NOT NULL
);

CREATE TABLE IF NOT EXISTS transactions (
    transaction_id INTEGER PRIMARY KEY,
    craft_id INTEGER NOT NULL,
    quantity INTEGER NOT NULL,
    actual_net_proceeds INTEGER NOT NULL,
    transaction_date TEXT NOT NULL,
    FOREIGN KEY (craft_id) REFERENCES crafts(craft_id)
);
"""


class WoWProfitTracker:

    def __init__(self, connection):
        self.connection = connection
        self.connection.execute("PRAGMA foreign_keys = ON")
        self.connection.executescript(SCHEMA)
    def add_craft(self, item_name, profession,
                  material_cost, expected_net_sale_value):
        self.connection.execute(
            """
            INSERT INTO crafts (
                item_name,
                profession,
                material_cost,
                expected_net_sale_value
            )
            VALUES (?,?,?,?)
            """,
            (item_name, profession, material_cost, expected_net_sale_value)
        )

        self.connection.commit()