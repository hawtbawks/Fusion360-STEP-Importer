# Fusion 360 STEP Importer

A simple Fusion 360 Python script that lets you import a `.step` or `.stp` file into your active design using a native file browser dialog.

---

## Features

- Opens a native file browser filtered to `.step` / `.stp` files
- Imports the selected file directly into the root component of your active design
- No hardcoded paths — everything is selected at runtime

---

## Requirements

- [Autodesk Fusion 360](https://www.autodesk.com/products/fusion-360/overview) (any recent version)
- No additional Python packages required — uses Fusion 360's built-in `adsk` API

---

## Installation

1. Clone or download this repository:
   ```bash
   git clone https://github.com/your-username/fusion360-step-importer.git
   ```

2. In Fusion 360, open the Scripts and Add-Ins dialog:
   - Windows/Linux: `Shift + S`
   - Or go to **Tools → Scripts and Add-Ins**

3. Under **My Scripts**, click the **+** (Add) button and navigate to the folder containing `import_step.py`.

---

## Usage

1. Open or create a design in Fusion 360.
2. Open **Tools → Scripts and Add-Ins** (`Shift + S`).
3. Select **import_step** from the My Scripts list.
4. Click **Run**.
5. A file browser will open — navigate to your `.step` or `.stp` file and click **Open**.
6. The file will be imported into your active design's root component.

---

## File Structure

```
fusion360-step-importer/
├── import_step.py   # Main script
└── README.md        # This file
```

---

## License

This project is licensed under the MIT License. See [LICENSE](LICENSE) for details.
