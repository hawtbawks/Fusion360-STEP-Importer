"""
Fusion 360 Script: Import STEP File (with File Browser)
Run this from: Tools > Scripts and Add-Ins > Scripts > Run
"""

import adsk.core
import adsk.fusion
import traceback
import os


def run(context):
    ui = None
    try:
        app = adsk.core.Application.get()
        ui = app.userInterface

        # Open file browser dialog filtered to STEP files
        file_dialog = ui.createFileDialog()
        file_dialog.title = "Select a STEP File to Import"
        file_dialog.filter = "STEP Files (*.step;*.stp);;All Files (*.*)"
        file_dialog.isMultiSelectEnabled = False

        result = file_dialog.showOpen()

        # User cancelled the dialog
        if result != adsk.core.DialogResults.DialogOK:
            return

        step_file_path = file_dialog.filename

        # Validate file exists
        if not os.path.isfile(step_file_path):
            ui.messageBox(f"File not found:\n{step_file_path}")
            return

        # Get the active design
        design = adsk.fusion.Design.cast(app.activeProduct)
        if not design:
            ui.messageBox("No active Fusion 360 design found. Please open or create a design first.")
            return

        root = design.rootComponent

        # Set up the STEP import options and import into root component
        import_manager = app.importManager
        step_options = import_manager.createSTEPImportOptions(step_file_path)
        import_manager.importToTarget(step_options, root)

        ui.messageBox(f"Successfully imported:\n{os.path.basename(step_file_path)}")

    except Exception:
        if ui:
            ui.messageBox(f"Import failed:\n{traceback.format_exc()}")


def stop(context):
    pass
