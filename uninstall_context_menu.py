
import winreg

EXTENSIONS = [
    ".pdf", ".docx", ".pptx", ".xlsx", ".xls",
    ".html", ".htm", ".txt", ".csv", ".json",
    ".xml", ".epub", ".png", ".jpg", ".jpeg"
]

def delete_tree(parent, path):
    try:
        with winreg.OpenKey(parent, path, 0,
                            winreg.KEY_READ | winreg.KEY_WRITE) as key:
            while True:
                try:
                    child = winreg.EnumKey(key, 0)
                    delete_tree(parent, path + "\\" + child)
                except OSError:
                    break

        winreg.DeleteKey(parent, path)

    except FileNotFoundError:
        pass


for ext in EXTENSIONS:
    path = (
        rf"Software\Classes\SystemFileAssociations"
        rf"\{ext}\shell\ConvertToMD"
    )
    delete_tree(winreg.HKEY_CURRENT_USER, path)

print("Context menu removed.")
