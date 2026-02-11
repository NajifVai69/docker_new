# backend/main.py
from pathlib import Path
import dotenv


def main():
    dotenv.load_dotenv()

    # Base path = directory where this file exists
    base_path = Path(__file__).resolve().parent
    print(f"Base path: {base_path}")

    file_path = base_path / "data" / "output_a.txt"

    # 🔥 Create parent directory if it doesn't exist
    file_path.parent.mkdir(parents=True, exist_ok=True)

    # Create + write file
    file_path.write_text("Hi Najif from backend\n")

    print(f"File written to: {file_path}")


if __name__ == "__main__":
    main()
