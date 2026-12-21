
import sys
from core_engine import process_folder

def main():
    if len(sys.argv) < 2:
        print("No files passed.")
        return

    files = sys.argv[1:]  # All selected files
    results = process_folder(files)

    # Optional: Print results to console (hidden when run via batch)
    for old, new, status in results:
        print(old, "=>", new, status)

if __name__ == "__main__":
    main()
