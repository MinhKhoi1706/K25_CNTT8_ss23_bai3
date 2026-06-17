from datetime import datetime


# Initial flights data
flights = [
    {"flight_id": "RA001", "passengers": 154,
        "depart_time": "2026-06-15 08:00:00", "duration_min": 120},
    {"flight_id": "RA002", "passengers": 85,
        "depart_time": "2026-06-15 13:30:00", "duration_min": 45},
]


def check_duplicate_id(flight_id: str, flight_list: list) -> bool:
    """Return True if flight_id already exists in flight_list.

    Normalize by stripping and uppercasing.
    """
    if not flight_id:
        return False
    norm = flight_id.strip().upper()
    for f in flight_list:
        if f.get("flight_id", "").strip().upper() == norm:
            return True
    return False


def add_flight(flight_id: str, passengers: int, depart_time: str, duration_min: int, flight_list: list) -> bool:
    """Try to add a flight to flight_list.

    Returns True if added, False otherwise (e.g., duplicate or invalid date format).
    Raises ValueError for invalid datetime format so caller can show message.
    """
    norm_id = flight_id.strip().upper()
    if check_duplicate_id(norm_id, flight_list):
        return False

    # Validate datetime format
    try:
        datetime.strptime(depart_time, "%Y-%m-%d %H:%M:%S")
    except ValueError:
        raise

    flight = {
        "flight_id": norm_id,
        "passengers": int(passengers),
        "depart_time": depart_time,
        "duration_min": int(duration_min),
    }
    flight_list.append(flight)
    return True


def get_flight_by_id(flight_id: str, flight_list: list):
    if not flight_id:
        return None
    norm = flight_id.strip().upper()
    for f in flight_list:
        if f.get("flight_id", "").strip().upper() == norm:
            return f
    return None
