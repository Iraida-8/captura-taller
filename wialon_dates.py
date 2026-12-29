import pandas as pd


FLEET_TIMES = ("Hora Posición", "Último Mensaje")


def fleet_dashboard(rows):
    """Convert Wialon Unix seconds to local wall time for Streamlit and Excel."""
    frame = pd.DataFrame(rows)
    for column in FLEET_TIMES:
        if column in frame:
            seconds = pd.to_numeric(frame[column], errors="coerce")
            frame[column] = (
                pd.to_datetime(seconds.where(seconds > 0), unit="s", utc=True, errors="coerce")
                .dt.tz_convert("America/Monterrey")
                .dt.tz_localize(None)
            )
    return frame
