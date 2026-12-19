import sys
from pathlib import Path

# make phase09_ai_agents/support importable (tests -> analyst_agent -> solutions|workspace -> phase09_ai_agents)
sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
