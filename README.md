
# RightClick2MD

Convert documents to Markdown directly from the Windows right-click context menu.

RightClick2MD is a lightweight Python utility that adds a **Convert to MD** option to Windows File Explorer. Select a document, right-click it, and generate a Markdown (`.md`) file in the same directory.

## Features

- Right-click document conversion.
- Supports multiple document formats through Microsoft MarkItDown.
- Automatically saves Markdown files beside the original documents.
- Prevents accidental overwriting of existing files.
- Supports multiple selected files (planned).
- Lightweight and easy to install.
- No administrator privileges required for installation.

## Supported Formats

| Format | Extensions |
|---|---|
| PDF | `.pdf` |
| Microsoft Word | `.docx` |
| Microsoft PowerPoint | `.pptx` |
| Microsoft Excel | `.xlsx`, `.xls` |
| HTML | `.html`, `.htm` |
| Text | `.txt` |
| CSV | `.csv` |
| JSON | `.json` |
| XML | `.xml` |
| EPUB | `.epub` |
| Images | `.png`, `.jpg`, `.jpeg` |

**Note:** Conversion quality depends on the document structure. Scanned PDFs may require OCR. Legacy Office formats such as `.doc` and `.ppt` may require conversion to modern formats first.

## Requirements

- Windows 10/11
- Python 3.10+
- pip

## Installation

### 1. Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/RightClick2MD.git
cd RightClick2MD
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Install the Windows context menu

```bash
python install_context_menu.py
```

The installation registers the conversion command in the current Windows user's Registry.

## Usage

1. Open Windows File Explorer.
2. Navigate to a supported document.
3. Right-click the document.
4. Select **Convert to MD**.
5. Your Markdown file will be generated in the same directory.

Example:

```text
Documents/
├── report.pdf
└── report.md
```

## Manual Conversion

You can also convert documents directly from the terminal:

```bash
python converter.py "C:\Users\YourName\Documents\report.pdf"
```

## Uninstallation

To remove the Windows context menu integration:

```bash
python uninstall_context_menu.py
```

## Project Structure

```text
RightClick2MD/
│
├── converter.py
├── install_context_menu.py
├── uninstall_context_menu.py
├── requirements.txt
└── README.md
```

## Roadmap

- [x] Basic document-to-Markdown conversion
- [x] Windows context menu integration
- [x] Automatic output generation
- [ ] Batch conversion
- [ ] OCR support for scanned PDFs
- [ ] Legacy DOC/PPT support
- [ ] Drag-and-drop interface
- [ ] Standalone Windows executable
- [ ] Windows 11 modern context menu integration

## Built With

- [Python](https://www.python.org/)
- [Microsoft MarkItDown](https://github.com/microsoft/markitdown)
- Windows Registry

## License

This project is licensed under the MIT License.
