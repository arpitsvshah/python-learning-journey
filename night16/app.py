"""Night 16: try three prompts, from vague to specific."""

from ai_client import ask, ask_stream, SETTINGS
from ollama import ResponseError

from pathlib import Path
import pandas as pd

INVENTORY = Path(__file__).parent / "data" / "inventory_sample.csv"

SYSTEM = """You are a Power Platform governance analyst.
Use only the data you are given, If something isn't in the data, say "not in the data".
Be brief and factual."""

DATA = """name,type,environment,owner,state,days_unused
Timesheet Export,Flow,PROD,dave (left the company),Off,442
Old Timesheet,App,PROD,dave (left the company),Active,424
Welcome Email,Flow,PROD,(no owner),On,30
Leave Request,App,PROD,alice,Active,23"""


def items_to_review(path: Path) -> pd.DataFrame:
    """PROD items that are Off or have no owner."""
    df = pd.read_csv(path, parse_dates=["last_used"])
    df["days_unused"] = (pd.Timestamp.today().normalize() - df["last_used"]).dt.days

    is_prod = df["environment"] == "PROD"
    off_or_no_owner = (df["state"] == "Off") | (df["owner"].isna())
    review = df[is_prod & off_or_no_owner].fillna({"owner": "(no owner)"})
    return review[["name", "type", "owner", "state", "days_unused"]]


def main() -> None:

    print(f"Model: {SETTINGS.model} at {SETTINGS.host}")

    print("\n# 1. Vague prompt, no data")
    print(ask("What are the governance risks in my environment?"))

    print("\n# 2. With a role and real data")
    print(ask(f"What are the governance risks here? \n\n {DATA}", system=SYSTEM))

    print("\n# 3. With a role, data and a fixed format")
    prompt = f"""List the 3 items that need attention first.
    
    Format each line exactly like this:
    <nam>:<risk in under 12 words> -> <next action>
    
    Data:
    {DATA}"""
    print(ask(prompt, system=SYSTEM))

    print("\n# 4. Streaming")
    ask_stream("Explain what a Power Platform DLP policy does in 5 sentences.")

    print("\n# 5. Real data from pandas")
    csv_data = items_to_review(INVENTORY).to_csv(index=False)
    print(csv_data)
    ask_stream(
        f"For each item, give the risk and one next action.\n\n{csv_data}",
        system=SYSTEM,
    )

if __name__ == "__main__":
    try:
        main()
    except ConnectionError:
        print("Can't reach Ollama. Is it running? Check the system tray.")
    except ResponseError as e:
        print(f"Ollama error: {e.error}")
