from pathlib import Path

PURCHASE_PART = "My last $100 buys a used bike, a lock and a map of the city, because wheels beat waiting"
PAYOFF_PART = "with a bike I can reach every free meal, cheap job and open door in town."
TEXT = ": ".join((PURCHASE_PART, PAYOFF_PART))


def main() -> None:
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_bytes(TEXT.encode("utf-8"))


if __name__ == "__main__":
    main()
