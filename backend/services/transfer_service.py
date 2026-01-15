def suggest_transfer():
    from services.inventory_service import get_current_inventory
    amount = get_current_inventory()["amount"]

    target = 50000000

    if amount < target:
        return {
            "direction": "调入",
            "amount": target - amount,
            "reason": "库存低于目标值"
        }
    elif amount > target:
        return {
            "direction": "调出",
            "amount": amount - target,
            "reason": "库存高于目标值"
        }
    else:
        return {"message": "无需调拨"}
