from langgraph.graph import StateGraph, END
from war_room.state import WarRoomState, TradeSetupInput
from war_room.agents import (
    bank_desk_trader_node,
    quant_researcher_node,
    prop_risk_officer_node,
    execution_commander_node,
)

def route_after_quant(state: WarRoomState) -> str:
    if state.get("bear_objection_critical") and state.get("rebuttal_round", 0) < 2:
        return "bank_rebuttal"
    return "prop_risk"

def build_war_room_graph():
    workflow = StateGraph(WarRoomState)
    workflow.add_node("bank_trader", bank_desk_trader_node)
    workflow.add_node("quant_researcher", quant_researcher_node)
    workflow.add_node("prop_risk", prop_risk_officer_node)
    workflow.add_node("commander", execution_commander_node)

    workflow.set_entry_point("bank_trader")
    workflow.add_edge("bank_trader", "quant_researcher")
    workflow.add_conditional_edges(
        "quant_researcher",
        route_after_quant,
        {
            "bank_rebuttal": "bank_trader",
            "prop_risk": "prop_risk",
        },
    )
    workflow.add_edge("prop_risk", "commander")
    workflow.add_edge("commander", END)
    return workflow.compile()

def run_war_room(setup_input: TradeSetupInput) -> WarRoomState:
    app = build_war_room_graph()
    initial_state: WarRoomState = {
        "setup": setup_input.model_dump(),
        "metrics": {},
        "debate_log": [],
        "rebuttal_round": 0,
        "bear_objection_critical": False,
        "risk_veto": False,
        "veto_reason": "",
        "final_ticket": {},
    }
    return app.invoke(initial_state)
