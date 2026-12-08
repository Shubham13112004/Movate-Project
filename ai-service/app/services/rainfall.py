from io import BytesIO
import numpy as np
import pandas as pd

REQUIRED = {"date", "rainfall_mm"}

def analyze_csv(data: bytes) -> dict:
    try:
        frame = pd.read_csv(BytesIO(data))
    except Exception as exc:
        raise ValueError(f"Could not read CSV: {exc}") from exc
    normalized = {str(c).strip().lower(): c for c in frame.columns}
    missing = REQUIRED - normalized.keys()
    if missing:
        raise ValueError("CSV must contain columns: date, rainfall_mm. Missing: " + ", ".join(sorted(missing)))
    rows = pd.DataFrame({"date": pd.to_datetime(frame[normalized["date"]], errors="coerce"),
                         "rainfall_mm": pd.to_numeric(frame[normalized["rainfall_mm"]], errors="coerce")})
    bad_date = rows.date.isna()
    bad_value = rows.rainfall_mm.isna() & ~bad_date
    missing_value_rows = rows.date.isna() | rows.rainfall_mm.isna()
    negative = rows.rainfall_mm.lt(0) & rows.rainfall_mm.notna()
    invalid = bad_date | bad_value | negative
    bad_records = [{"row": int(i + 2), "reason": "invalid date" if bad_date.iloc[i] else "missing/non-numeric rainfall" if bad_value.iloc[i] else "negative rainfall"}
                   for i in np.flatnonzero(invalid.to_numpy())[:100]]
    valid = rows.loc[~invalid].copy()
    if valid.empty:
        raise ValueError("No valid rainfall records remain after removing invalid rows.")
    valid["year"] = valid.date.dt.year
    valid["month"] = valid.date.dt.month
    monthly = valid.groupby(["year", "month"], as_index=False).rainfall_mm.sum().round(2)
    yearly = valid.groupby("year", as_index=False).rainfall_mm.sum().round(2)
    return {"data_type": "uploaded_historical_observations", "forecast": False,
        "source_note": "Summaries use only valid records in the uploaded CSV; they are not forecasts.",
        "columns_used": ["date", "rainfall_mm"], "input_rows": int(len(frame)), "valid_rows": int(len(valid)),
        "invalid_rows": int(invalid.sum()), "invalid_records_truncated": int(invalid.sum()) > len(bad_records),
        "invalid_records": bad_records, "missing_value_rows_dropped": int(missing_value_rows.sum()),
        "rainfall_mm": {"average_per_record": round(float(valid.rainfall_mm.mean()), 2),
            "minimum_record": round(float(valid.rainfall_mm.min()), 2), "maximum_record": round(float(valid.rainfall_mm.max()), 2),
            "total": round(float(valid.rainfall_mm.sum()), 2)},
        "monthly": monthly.to_dict(orient="records"), "yearly": yearly.to_dict(orient="records")}
