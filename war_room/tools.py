def calculate_position_metrics(
    account_balance: float,
    risk_percent: float,
    entry_price: float,
    stop_loss: float,
    take_profit: float,
    pip_value_per_lot: float = 10.0,
    pip_size: float = 0.01,
) -> dict:
    sl_distance = abs(entry_price - stop_loss)
    tp_distance = abs(take_profit - entry_price)
    if sl_distance == 0:
        return {"valid": False, "reason": "Stop loss cannot equal entry price."}
    rr_ratio = round(tp_distance / sl_distance, 2)
    sl_pips = round(sl_distance / pip_size, 1)
    risk_dollars = round(account_balance * (risk_percent / 100.0), 2)
    lot_size = round(risk_dollars / (sl_pips * pip_value_per_lot), 2)
    return {
        "valid": True,
        "risk_dollars": risk_dollars,
        "sl_pips": sl_pips,
        "rr_ratio": rr_ratio,
        "recommended_lots": max(0.01, lot_size),
    }
