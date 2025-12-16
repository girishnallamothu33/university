"""
Student Portal - Main Application
A simple and interactive frontend application for students
"""

import tkinter as tk
from tkinter import ttk, messagebox
from login_screen import LoginScreen
from dashboard import Dashboard
from profile_screen import ProfileScreen
from courses_screen import CoursesScreen


class StudentPortal:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("Student Portal")
        self.root.geometry("1000x700")
        self.root.configure(bg="#f0f0f0")
        
        # Center the window
        self.center_window()
        
        # Current user data (mock data for demo)
        self.current_user = None
        
        # Initialize screens
        self.login_screen = LoginScreen(self.root, self.on_login_success)
        self.dashboard = None
        self.profile_screen = None
        self.courses_screen = None
        
        # Show login screen initially
        self.show_login()
    
    def center_window(self):
        """Center the window on the screen"""
        self.root.update_idletasks()
        width = self.root.winfo_width()
        height = self.root.winfo_height()
        x = (self.root.winfo_screenwidth() // 2) - (width // 2)
        y = (self.root.winfo_screenheight() // 2) - (height // 2)
        self.root.geometry(f'{width}x{height}+{x}+{y}')
    
    def show_login(self):
        """Show the login screen"""
        self.clear_screen()
        self.login_screen.show()
    
    def on_login_success(self, username):
        """Handle successful login"""
        # Mock user data
        self.current_user = {
            "username": username,
            "name": "John Doe",
            "student_id": "STU2024001",
            "email": f"{username}@university.edu",
            "major": "Computer Science",
            "year": "Junior",
            "gpa": "3.75"
        }
        self.show_dashboard()
    
    def show_dashboard(self):
        """Show the dashboard"""
        self.clear_screen()
        if self.dashboard is None:
            self.dashboard = Dashboard(
                self.root,
                self.current_user,
                self.show_profile,
                self.show_courses,
                self.logout
            )
        else:
            self.dashboard.update_user(self.current_user)
        self.dashboard.show()
    
    def show_profile(self):
        """Show the profile screen"""
        self.clear_screen()
        if self.profile_screen is None:
            self.profile_screen = ProfileScreen(
                self.root,
                self.current_user,
                self.show_dashboard
            )
        else:
            self.profile_screen.update_user(self.current_user)
        self.profile_screen.show()
    
    def show_courses(self):
        """Show the courses screen"""
        self.clear_screen()
        if self.courses_screen is None:
            self.courses_screen = CoursesScreen(
                self.root,
                self.current_user,
                self.show_dashboard
            )
        self.courses_screen.show()
    
    def logout(self):
        """Handle logout"""
        self.current_user = None
        self.show_login()
    
    def clear_screen(self):
        """Clear all widgets from the root window"""
        for widget in self.root.winfo_children():
            widget.destroy()
    
    def run(self):
        """Start the application"""
        self.root.mainloop()


if __name__ == "__main__":
    app = StudentPortal()
    app.run()

