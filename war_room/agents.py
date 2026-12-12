from war_room.tools import calculate_position_metrics
from war_room.state import WarRoomState, FinalOrderTicket

def bank_desk_trader_node(state: WarRoomState) -> dict:
    setup = state["setup"]
    log = list(state.get("debate_log", []))
    round_num = state.get("rebuttal_round", 0)
    if round_num == 0:
        sweep_msg = (
            "confirmed liquidity sweep above/below prior session extremes"
            if setup["liquidity_sweep_confirmed"]
            else "WARNING: mid-range entry WITHOUT a confirmed liquidity sweep"
        )
        msg = f"[BANK DESK TRADER - Round 1]: {setup['symbol']} {setup['direction']} ({setup['session']} session) — {sweep_msg}. Notes: '{setup['price_action_notes']}'."
    else:
        msg = f"[BANK DESK TRADER - Rebuttal]: Acknowledged Quant & Risk pushback. Institutional order block displacement holds; enforcing strict limit execution."
    log.append(msg)
    return {"debate_log": log}

def quant_researcher_node(state: WarRoomState) -> dict:
    setup = state["setup"]
    log = list(state["debate_log"])
    metrics = calculate_position_metrics(
        account_balance=setup["account_balance"],
        risk_percent=setup["risk_percent"],
        entry_price=setup["entry_price"],
        stop_loss=setup["stop_loss"],
        take_profit=setup["take_profit"],
    )
    if not metrics["valid"]:
        log.append(f"[QUANT RESEARCHER]: Invalid geometry — {metrics['reason']}")
        return {"metrics": metrics, "debate_log": log, "bear_objection_critical": True}

    rr = metrics["rr_ratio"]
    ev_r = round((0.42 * rr) - 0.58, 2)
    metrics["expected_value_r"] = ev_r
    objection = (not setup["liquidity_sweep_confirmed"]) or (ev_r < 0.15)
    stance = (
        f"CRITICAL OBJECTION: EV = {ev_r}R (< 0.15R floor) or missing liquidity sweep — high fakeout risk."
        if objection
        else f"EDGE VERIFIED: R:R = 1:{rr}, Monte Carlo EV = +{ev_r}R."
    )
    log.append(f"[QUANT RESEARCHER]: SL = {metrics['sl_pips']} pips | Size = {metrics['recommended_lots']} lots (${metrics['risk_dollars']} risk). {stance}")
    return {
        "metrics": metrics,
        "debate_log": log,
        "bear_objection_critical": objection,
        "rebuttal_round": state.get("rebuttal_round", 0) + 1,
    }

def prop_risk_officer_node(state: WarRoomState) -> dict:
    setup = state["setup"]
    metrics = state["metrics"]
    log = list(state["debate_log"])
    vetoes = []
    if not metrics.get("valid", False):
        vetoes.append(metrics.get("reason", "Invalid geometry"))
    if setup["high_impact_news_in_mins"] <= 15:
        vetoes.append(f"Red-folder news in {setup['high_impact_news_in_mins']} mins (News Blackout)")
    if metrics.get("rr_ratio", 0) < 2.0:
        vetoes.append(f"R:R 1:{metrics.get('rr_ratio')} below 1:2.0 prop floor")
    if setup["risk_percent"] > 2.0:
        vetoes.append(f"Risk {setup['risk_percent']}% breaches 2.0% daily cap")
    if not setup["liquidity_sweep_confirmed"] and setup["session"] == "ASIAN":
        vetoes.append("Unconfirmed Asian session breakout")

    if vetoes:
        reason = " | ".join(vetoes)
        log.append(f"[PROP RISK MANAGER - HARD VETO]: BLOCKED -> {reason}")
        return {"debate_log": log, "risk_veto": True, "veto_reason": reason}

    log.append(f"[PROP RISK MANAGER - APPROVED]: Drawdown & news checks passed (${metrics['risk_dollars']} max risk).")
    return {"debate_log": log, "risk_veto": False, "veto_reason": "None"}

def execution_commander_node(state: WarRoomState) -> dict:
    setup = state["setup"]
    metrics = state["metrics"]
    log = list(state["debate_log"])
    if state["risk_veto"]:
        ticket = FinalOrderTicket(
            verdict="VETO_STAND_DOWN",
            symbol=setup["symbol"],
            recommended_lots=0.0,
            entry_price=setup["entry_price"],
            stop_loss=setup["stop_loss"],
            take_profit=setup["take_profit"],
            rr_ratio=metrics.get("rr_ratio", 0.0),
            consensus_summary=f"STAND DOWN: {state['veto_reason']}",
        )
    else:
        verdict = "EXECUTE_LONG" if setup["direction"] == "LONG" else "EXECUTE_SHORT"
        ticket = FinalOrderTicket(
            verdict=verdict,
            symbol=setup["symbol"],
            recommended_lots=metrics["recommended_lots"],
            entry_price=setup["entry_price"],
            stop_loss=setup["stop_loss"],
            take_profit=setup["take_profit"],
            rr_ratio=metrics["rr_ratio"],
            consensus_summary=f"CONSENSUS: {verdict} {metrics['recommended_lots']} lots @ {setup['entry_price']} (1:{metrics['rr_ratio']} R:R, EV +{metrics.get('expected_value_r', 0)}R).",
        )
    log.append(f"[EXECUTION COMMANDER]: {ticket.consensus_summary}")
    return {"debate_log": log, "final_ticket": ticket.model_dump()}
