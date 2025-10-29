from pathlib import Path
from datetime import datetime
import pandas as pd


def export_daily_excel(kpis: dict, output_dir: str = "reports") -> str:
    Path(output_dir).mkdir(parents=True, exist_ok=True)
    ts = datetime.utcnow().strftime("%Y-%m-%d")
    path = f"{output_dir}/daily_kpis_{ts}.xlsx"
    df = pd.DataFrame([kpis])
    df.to_excel(path, index=False)
    return path


