
import sys
import winreg
from pathlib import Path

# Supported extensions
EXTENSIONS = [
    ".pdf",
    ".docx",
    ".pptx",
    ".xlsx",
    ".xls",
    ".html",
    ".htm",
    ".txt",
    ".csv",
    ".json",
    ".xml",
    ".epub",
    ".png",
    ".jpg",
    ".jpeg",
]

PROJECT_DIR = Path(__file__).resolve().parent
CONVERTER = PROJECT_DIR / "converter.py"

PYTHON = Path(sys.executable).with_name("pythonw.exe")

MENU_NAME = "Convert to MD"


def install():
    for extension in EXTENSIONS:

        key_path = (
            rf"Software\Classes\SystemFileAssociations"
            rf"\{extension}\shell\ConvertToMD\command"
        )

        with winreg.CreateKey(
            winreg.HKEY_CURRENT_USER,
            key_path
        ) as key:

            command = (
                f'"{PYTHON}" "{CONVERTER}" "%1"'
            )

            winreg.SetValueEx(
                key,
                "",
                0,
                winreg.REG_SZ,
                command
            )

        # Set the displayed menu name
        parent_path = key_path.rsplit("\\", 1)[0]

        with winreg.CreateKey(
            winreg.HKEY_CURRENT_USER,
            parent_path
        ) as key:

            winreg.SetValueEx(
                key,
                "MUIVerb",
                0,
                winreg.REG_SZ,
                MENU_NAME
            )

    print("Context menu installed successfully!")

#dd
a = "a"
if __name__ == "__main__":
    install()
