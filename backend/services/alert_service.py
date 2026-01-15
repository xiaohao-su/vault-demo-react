def check_alert():
    SAFE_MIN = 45000000
    SAFE_MAX = 55000000

    from services.inventory_service import get_current_inventory
    amount = get_current_inventory()["amount"]

    if amount < SAFE_MIN:
        return {"alert": "库存偏低", "level": "HIGH"}
    elif amount > SAFE_MAX:
        return {"alert": "库存偏高", "level": "MEDIUM"}
    else:
        return {"alert": "库存正常", "level": "OK"}
