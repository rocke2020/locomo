"""Load and explore the LoCoMo dataset structure."""

import json
from pathlib import Path


def load_locomo(path: str | Path | None = None) -> list[dict]:
    if path is None:
        path = Path(__file__).resolve().parent.parent / "data" / "locomo10.json"
    with open(path) as f:
        return json.load(f)


def print_data_structure(data: list[dict]):
    print(f"=== LoCoMo Dataset Structure ===\n")
    print(f"Top level: list of {len(data)} conversations\n")

    # Conversation-level keys
    sample = data[0]
    print(f"--- Conversation (sample) keys ---")
    print(f"  {list(sample.keys())}\n")

    # Conversation detail
    conv = sample["conversation"]
    print(f"--- Conversation dict keys (first 10) ---")
    print(f"  {list(conv.keys())[:10]}\n")

    # Speakers
    print(f"  speaker_a: {conv['speaker_a']}")
    print(f"  speaker_b: {conv['speaker_b']}\n")

    # Sessions
    session_keys = sorted(
        [k for k in conv if k.startswith("session_") and not k.endswith("date_time")],
        key=lambda k: int(k.split("_")[1]),
    )
    print(f"  Number of sessions: {len(session_keys)}\n")

    # Session structure
    print(f"--- Session structure (session_1) ---")
    print(f"  Timestamp: {conv['session_1_date_time']}")
    s1 = conv["session_1"]
    print(f"  Type: list of {len(s1)} turns\n")

    # Turn structure
    print(f"--- Turn structure (first turn) ---")
    turn = s1[0]
    print(f"  Keys: {list(turn.keys())}")
    print(f"  Example: {json.dumps(turn, indent=4)}\n")

    # Turn with image (if any)
    for sk in session_keys:
        for t in conv[sk]:
            if "img_url" in t:
                print(f"--- Turn with image (example) ---")
                print(f"  Keys: {list(t.keys())}")
                print(f"  Example: {json.dumps(t, indent=4)}")
                return
    print("  (No image turns found in this conversation)")


def print_all_conversations_summary(data: list[dict]):
    print(f"\n=== All Conversations Summary ===\n")
    print(f"{'#':<4} {'sample_id':<12} {'sessions':<10} {'turns':<8} {'date range'}")
    print("-" * 80)
    for i, sample in enumerate(data):
        conv = sample["conversation"]
        session_keys = [
            k for k in conv if k.startswith("session_") and not k.endswith("date_time")
        ]
        total_turns = sum(len(conv[sk]) for sk in session_keys)
        n_sessions = len(session_keys)
        first_date = conv.get("session_1_date_time", "?")
        last_date = conv.get(f"session_{n_sessions}_date_time", "?")
        print(
            f"{i+1:<4} {sample['sample_id']:<12} {n_sessions:<10} {total_turns:<8} {first_date} -> {last_date}"
        )


if __name__ == "__main__":
    data = load_locomo()
    print_data_structure(data)
    print_all_conversations_summary(data)
