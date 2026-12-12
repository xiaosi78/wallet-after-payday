# A wallet audits the four hours after payday.
import os
from pathlib import Path

LEDGER_LINE = "At 8 a.m. I held $1,886 and your 'new budget'; by noon, $1,475 rent, $212 sushi for six, Marco's $80 'till Friday' and a $109.84 gym renewal left me guarding $9.16."
EXPECTED_SIZE = 164
def output_target() -> Path:
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    folder.mkdir(parents=True, exist_ok=True)
    return folder / "entry.txt"

def main() -> None:
    destination = output_target()
    payload = LEDGER_LINE.encode("utf-8")
    assert len(payload) == EXPECTED_SIZE
    destination.write_bytes(payload)
    os.chmod(destination, 0o644)
    if destination.read_bytes() != payload:
        raise RuntimeError("entry.txt verification failed")
    print(LEDGER_LINE)

if __name__ == "__main__":
    main()
