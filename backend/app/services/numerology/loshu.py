"""
Lo Shu Grid — counts digits 1-9 from date of birth.
Derives missing, repeated, and plane analysis.
"""

from backend.app.services.numerology.calculator import _parse_dob


def generate_lo_shu_grid(date_of_birth) -> dict:
    """Count occurrences of digits 1-9 in DOB (excluding zeros)."""
    dob = _parse_dob(date_of_birth)
    digits_str = f"{dob.day:02d}{dob.month:02d}{dob.year}"
    grid = {i: 0 for i in range(1, 10)}

    for ch in digits_str:
        if ch.isdigit() and ch != "0":
            d = int(ch)
            grid[d] += 1

    return grid


def get_missing_numbers(grid: dict) -> list:
    """Digits absent from DOB."""
    return [n for n, count in grid.items() if count == 0]


def get_repeated_numbers(grid: dict) -> list:
    """Digits appearing more than once."""
    return [{"number": n, "count": c} for n, c in grid.items() if c > 1]


def get_present_numbers(grid: dict) -> list:
    """Digits that appear at least once."""
    return [n for n, count in grid.items() if count > 0]


def get_plane_strength(grid: dict) -> dict:
    """Mental / emotional / practical planes from Lo Shu lines."""
    # Rows: 4-9-2 (mental top), 3-5-7 (emotional), 8-1-6 (practical
    mental = grid[4] + grid[9] + grid[2]
    emotional = grid[3] + grid[5] + grid[7]
    practical = grid[8] + grid[1] + grid[6]

    def label(score):
        if score >= 3:
            return "सशक्त"
        if score >= 1:
            return "मध्यम"
        return "संतुलन आवश्यक"

    return {
        "mental_plane": {"score": mental, "level": label(mental)},
        "emotional_plane": {"score": emotional, "level": label(emotional)},
        "practical_plane": {"score": practical, "level": label(practical)},
    }


def get_loshu_lucky_numbers(grid: dict, missing: list) -> list:
    """Suggest lucky numbers from present strong digits + fill gaps."""
    strong = [n for n, c in grid.items() if c >= 2]
    fill = [n for n in missing[:2]]  # remedial focus on first missing
    combined = list(dict.fromkeys(strong + fill + [5]))  # 5 = center balance
    return combined[:5]


def analyze_loshu(date_of_birth) -> dict:
    """Full Lo Shu analysis package."""
    grid = generate_lo_shu_grid(date_of_birth)
    missing = get_missing_numbers(grid)
    repeated = get_repeated_numbers(grid)
    return {
        "grid": grid,
        "missing_numbers": missing,
        "repeated_numbers": repeated,
        "present_numbers": get_present_numbers(grid),
        "planes": get_plane_strength(grid),
        "lucky_numbers": get_loshu_lucky_numbers(grid, missing),
    }
