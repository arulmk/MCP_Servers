import shutil
from config.settings import settings

def main() -> None:
    tesseract_path = shutil.which("tesseract")
    print(f"ALLOWED_HOST={settings.allowed_host}")
    print(f"TESSERACT={tesseract_path or 'MISSING'}")

if __name__ == "__main__":
    main()
