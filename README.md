cat << 'END_README' > README.md
# LangGraph Multi-Agent Institutional Trading War Room

[![LangGraph Trading War Room CI](https://github.com)](https://github.com)
![Python 3.11+](https://shields.io)
![LangGraph](https://shields.io)
![Pydantic](https://shields.io)

A stateful, cyclic **Multi-Agent Trading Desk Simulator** built with **LangGraph, Python, and Pydantic**, featuring deterministic position-sizing tools, adversarial quant rebuttals, hard prop-firm risk vetoes, and automated **GitHub Actions CI** tests.

## Multi-Agent Desk Roster & Cyclic Graph
1. **Bank Desk Trader (`war_room/agents.py`):** Evaluates session timing (Asian, London, New York), institutional liquidity sweeps, and displacement notes.
2. **Statistical Quant Researcher (`war_room/tools.py` & `agents.py`):** Computes exact pip distance, dynamic lot sizing, Risk-to-Reward ratios, and Expected Value (`EV`). Triggers a **cyclic rebuttal loop** back to the Bank Desk Trader if `EV < 0.15R` or a liquidity sweep is unconfirmed.
3. **Prop Risk Manager (`war_room/agents.py`):** Enforces hard drawdown limits (`<= 2.0%`), minimum `1:2.0` R:R floors, and red-folder news blackout windows (`<= 15 mins`) with unilateral veto power.
4. **Execution Commander (`war_room/state.py` & `agents.py`):** Synthesizes the debate transcript into a strictly validated Pydantic `FinalOrderTicket` (`EXECUTE_LONG`, `EXECUTE_SHORT`, or `VETO_STAND_DOWN`).

## Quickstart
* **Run the live multi-agent battle simulation:** `python run_demo.py`
* **Run automated pytest verification:** `pytest -v`
END_README

git add . && git commit -m "feat: add LangGraph multi-agent institutional trading war room" && git push origin main

