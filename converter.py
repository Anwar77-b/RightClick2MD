
import sys
from pathlib import Path
from tkinter import Tk, messagebox
from markitdown import MarkItDown


def convert_to_markdown(file_path):
    source = Path(file_path).resolve()

    if not source.is_file():
        raise FileNotFoundError(f"File not found: {source}")

    # Generate output beside the original file
    output = source.with_suffix(".md")

    # Avoid overwriting existing Markdown files
    if output.exists():
        counter = 1
        while True:
            candidate = source.with_name(
                f"{source.stem}_{counter}.md"
            )
            if not candidate.exists():
                output = candidate
                break
            counter += 1

    converter = MarkItDown(enable_plugins=False)

    result = converter.convert_local(str(source))

    output.write_text(
        result.markdown,
        encoding="utf-8"
    )

    return output


def main():
    if len(sys.argv) < 2:
        return

    root = Tk()
    root.withdraw()

    try:
        for file_path in sys.argv[1:]:
            output = convert_to_markdown(file_path)

        messagebox.showinfo(
            "Conversion successful",
            f"Markdown created:\n{output}"
        )

    except Exception as error:
        messagebox.showerror(
            "Conversion failed",
            str(error)
        )

    finally:
        root.destroy()


if __name__ == "__main__":
    main()
