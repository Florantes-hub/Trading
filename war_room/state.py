from typing import TypedDict, Literal
from pydantic import BaseModel, Field

class TradeSetupInput(BaseModel):
    symbol: str
    session: Literal["ASIAN", "LONDON", "NEW_YORK"]
    direction: Literal["LONG", "SHORT"]
    account_balance: float = Field(gt=0)
    risk_percent: float = Field(gt=0, le=5.0)
    entry_price: float
    stop_loss: float
    take_profit: float
    liquidity_sweep_confirmed: bool
    high_impact_news_in_mins: int
    price_action_notes: str

class FinalOrderTicket(BaseModel):
    verdict: Literal["EXECUTE_LONG", "EXECUTE_SHORT", "VETO_STAND_DOWN"]
    symbol: str
    recommended_lots: float
    entry_price: float
    stop_loss: float
    take_profit: float
    rr_ratio: float
    consensus_summary: str

class WarRoomState(TypedDict):
    setup: dict
    metrics: dict
    debate_log: list[str]
    rebuttal_round: int
    bear_objection_critical: bool
    risk_veto: bool
    veto_reason: str
    final_ticket: dict
