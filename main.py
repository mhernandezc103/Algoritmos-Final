"""
Advanced Text Editor in Python with Tkinter
=============================================

This module implements a GUI (Graphical User Interface) application 
for text editing, similar to a notepad, but with enhanced functionalities.

Main features:
--------------
- Opening, editing and saving files (.txt, .py, .cpp, etc.)
- Support for multiple encodings (UTF-8, Latin-1, UTF-16)
- Unlimited undo/redo system
- Advanced search with match highlighting
- Copy, cut, paste, select all
- Change detection and warnings before closing or opening a new file
- Creation of backups (.bak) before overwriting files
- Robust error handling with logs and user messages
- Information window and credits for the development group

Authorship:
-----------
Universidad Mariano Gálvez de Guatemala  
Course: Algoritmos - Sección C  
Year: 2025  

Members:
- Marlon Hernández - ID: 7690-25-19080  
- Pamela Alvarado - ID: [Add]  
- Anderson Palma - ID: [Add]  
"""

import tkinter as tk
from text_editor import TextEditor
from config.logger_config import setup_logging
import logging
from tkinter import messagebox

def main():
    """
    Main function with global error handling
    """
    try:
        # Setup logging configuration
        setup_logging()
        
        root = tk.Tk()
        app = TextEditor(root)
        root.mainloop()
        
    except Exception as e:
        logging.critical(f"Critical error starting the application: {e}")
        messagebox.showerror(
            "Critical Error", 
            f"Could not start the application:\n{str(e)}\n\n"
            "Verify that all modules are installed correctly."
        )

if __name__ == "__main__":
    main()