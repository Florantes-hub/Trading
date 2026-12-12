import json
from war_room.state import TradeSetupInput
from war_room.graph import run_war_room

scenarios = [
    (
        "SCENARIO 1: Clean London Session XAUUSD Liquidity Sweep",
        TradeSetupInput(
            symbol="XAUUSD",
            session="LONDON",
            direction="LONG",
            account_balance=5000.0,
            risk_percent=1.0,
            entry_price=2650.00,
            stop_loss=2645.00,
            take_profit=2665.00,
            liquidity_sweep_confirmed=True,
            high_impact_news_in_mins=120,
            price_action_notes="Swept Asian low at 2646.20 with strong M15 bullish displacement.",
        ),
    ),
    (
        "SCENARIO 2: Reckless Asian Fakeout 5 Mins Before NFP News",
        TradeSetupInput(
            symbol="XAUUSD",
            session="ASIAN",
            direction="SHORT",
            account_balance=5000.0,
            risk_percent=3.5,
            entry_price=2655.00,
            stop_loss=2660.00,
            take_profit=2650.00,
            liquidity_sweep_confirmed=False,
            high_impact_news_in_mins=5,
            price_action_notes="Chasing red candle mid-range before red-folder news.",
        ),
    ),
]

for title, setup in scenarios:
    print("\n" + "=" * 72)
    print(title)
    print("=" * 72)
    result = run_war_room(setup)
    for line in result["debate_log"]:
        print(line)
    print("\nFINAL PYDANTIC ORDER TICKET:")
    print(json.dumps(result["final_ticket"], indent=2))
