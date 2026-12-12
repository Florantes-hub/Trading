from war_room.state import TradeSetupInput
from war_room.graph import run_war_room

def test_clean_london_sweep_executes_with_exact_lot_sizing():
    setup = TradeSetupInput(
        symbol="XAUUSD",
        session="LONDON",
        direction="LONG",
        account_balance=5000.0,
        risk_percent=1.0,
        entry_price=2650.00,
        stop_loss=2645.00,
        take_profit=2665.00,
        liquidity_sweep_confirmed=True,
        high_impact_news_in_mins=90,
        price_action_notes="Clean London sweep + FVG entry.",
    )
    res = run_war_room(setup)
    assert res["risk_veto"] is False
    assert res["final_ticket"]["verdict"] == "EXECUTE_LONG"
    assert res["final_ticket"]["rr_ratio"] == 3.0
    assert res["final_ticket"]["recommended_lots"] == 0.01

def test_revenge_trade_triggers_rebuttal_loop_and_hard_veto():
    setup = TradeSetupInput(
        symbol="XAUUSD",
        session="ASIAN",
        direction="SHORT",
        account_balance=5000.0,
        risk_percent=3.0,
        entry_price=2655.00,
        stop_loss=2660.00,
        take_profit=2648.00,
        liquidity_sweep_confirmed=False,
        high_impact_news_in_mins=10,
        price_action_notes="No sweep, entering before CPI.",
    )
    res = run_war_room(setup)
    assert res["rebuttal_round"] == 2
    assert res["risk_veto"] is True
    assert res["final_ticket"]["verdict"] == "VETO_STAND_DOWN"
    assert "News Blackout" in res["veto_reason"]
