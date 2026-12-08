from dataclasses import dataclass


@dataclass
class Craft:
    craft_id: int
    item_name: str
    profession: str
    material_cost: int
    expected_net_sale_value: int
    
@dataclass
class Transaction:
    transaction_id: int
    craft_id: int
    quantity: int
    actual_net_proceeds: int
    transaction_date: str
    
class CraftNotFoundError(Exception):
    pass