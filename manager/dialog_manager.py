"""
Dialog management module
Handles all information dialogs and windows
"""

from tkinter import messagebox
import webbrowser

class DialogManager:
    """
    Class responsible for managing information dialogs
    """
    
    def __init__(self, editor):
        """
        Initializes dialog manager
        
        Args:
            editor: Reference to the main TextEditor instance
        """
        self.editor = editor
    
    def show_info(self):
        """Shows information about the application"""
        info = """
        Advanced Text Editor
        Version: 2.0
        
        Features:
        - Open and edit multiple file types
        - Support for different encodings
        - Save and save as with automatic backup
        - Advanced search with highlighting
        - Unlimited undo/redo
        - Robust error handling
        - Activity and error logging
        
        License: GPL v3.0
        Developed with Python and Tkinter
        
        © 2025 - All rights reserved
        """
        messagebox.showinfo("Information", info)
    
    def open_manual(self):
        """Opens the user manual"""
        try:
            # Manual URL or repository
            manual_url = "https://github.com/your-username/your-repository"
            webbrowser.open(manual_url)
        except Exception as e:
            self.editor.error_handler.handle_error("open manual", e)
    
    def show_members(self):
        """Shows information about group members"""
        members = """
        GROUP INFORMATION
        
        Name: Marlon Hernández
        ID: 7690-25-19080
        
        Name: Pamela Alvarado
        ID: [Add ID]

        Name: Anderson Palma
        ID: [Add ID]
        
        Canvas Group Number: [Number]
        
        Course: Algoritmos - Section C
        University: Universidad Mariano Gálvez de Guatemala
        Year: 2025
        """
        messagebox.showinfo("Group Members", members)
