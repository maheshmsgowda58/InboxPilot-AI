
from pathlib import Path


def load_policy(policy_path: str = "config/reply_policy.txt") -> str:
    """Load the customer support policy from a UTF-8 text file."""

    path = Path(policy_path)

    if not path.exists():
        raise FileNotFoundError(
            f"Policy file not found: {path.resolve()}"
        )

    policy = path.read_text(encoding="utf-8").strip()

    if not policy:
        raise ValueError("The policy file is empty.")

    return policy


if __name__ == "__main__":
    policy_text = load_policy()

    print("Policy loaded successfully!")
    print(f"Characters loaded: {len(policy_text)}")
    print("\nPolicy preview:\n")
    print(policy_text[:300])
