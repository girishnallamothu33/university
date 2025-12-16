"""
Login Screen Module
Provides a modern login interface for students
"""

import tkinter as tk
from tkinter import ttk, messagebox


class LoginScreen:
    def __init__(self, root, on_login_success):
        self.root = root
        self.on_login_success = on_login_success
        self.frame = None
        
        # Mock credentials for demo
        self.valid_credentials = {
            "student": "password",
            "admin": "admin123",
            "john": "pass123"
        }
    
    def show(self):
        """Display the login screen"""
        # Main container frame
        self.frame = tk.Frame(self.root, bg="#ffffff")
        self.frame.pack(fill=tk.BOTH, expand=True)
        
        # Create a centered container
        center_frame = tk.Frame(self.frame, bg="#ffffff")
        center_frame.place(relx=0.5, rely=0.5, anchor=tk.CENTER)
        
        # Title
        title_label = tk.Label(
            center_frame,
            text="Student Portal",
            font=("Arial", 32, "bold"),
            bg="#ffffff",
            fg="#2c3e50"
        )
        title_label.pack(pady=(0, 10))
        
        subtitle_label = tk.Label(
            center_frame,
            text="Welcome Back! Please login to continue",
            font=("Arial", 12),
            bg="#ffffff",
            fg="#7f8c8d"
        )
        subtitle_label.pack(pady=(0, 40))
        
        # Login form container
        form_frame = tk.Frame(center_frame, bg="#ffffff")
        form_frame.pack()
        
        # Username field
        username_label = tk.Label(
            form_frame,
            text="Username",
            font=("Arial", 11, "bold"),
            bg="#ffffff",
            fg="#34495e",
            anchor="w"
        )
        username_label.pack(fill=tk.X, pady=(0, 5))
        
        self.username_entry = tk.Entry(
            form_frame,
            font=("Arial", 12),
            width=30,
            relief=tk.FLAT,
            bg="#ecf0f1",
            fg="#2c3e50",
            insertbackground="#2c3e50"
        )
        self.username_entry.pack(pady=(0, 20), ipady=8, padx=5)
        self.username_entry.bind("<Return>", lambda e: self.attempt_login())
        
        # Password field
        password_label = tk.Label(
            form_frame,
            text="Password",
            font=("Arial", 11, "bold"),
            bg="#ffffff",
            fg="#34495e",
            anchor="w"
        )
        password_label.pack(fill=tk.X, pady=(0, 5))
        
        self.password_entry = tk.Entry(
            form_frame,
            font=("Arial", 12),
            width=30,
            show="•",
            relief=tk.FLAT,
            bg="#ecf0f1",
            fg="#2c3e50",
            insertbackground="#2c3e50"
        )
        self.password_entry.pack(pady=(0, 30), ipady=8, padx=5)
        self.password_entry.bind("<Return>", lambda e: self.attempt_login())
        
        # Login button
        login_button = tk.Button(
            form_frame,
            text="Login",
            font=("Arial", 12, "bold"),
            bg="#3498db",
            fg="#ffffff",
            activebackground="#2980b9",
            activeforeground="#ffffff",
            relief=tk.FLAT,
            cursor="hand2",
            command=self.attempt_login,
            width=25,
            height=2
        )
        login_button.pack(pady=(0, 15))
        
        # Demo credentials hint
        hint_label = tk.Label(
            form_frame,
            text="Demo: student/password, admin/admin123, john/pass123",
            font=("Arial", 9),
            bg="#ffffff",
            fg="#95a5a6",
            cursor="hand2"
        )
        hint_label.pack()
        
        # Focus on username entry
        self.username_entry.focus()
    
    def attempt_login(self):
        """Attempt to login with provided credentials"""
        username = self.username_entry.get().strip()
        password = self.password_entry.get().strip()
        
        if not username or not password:
            messagebox.showerror("Error", "Please enter both username and password")
            return
        
        # Check credentials
        if username in self.valid_credentials and self.valid_credentials[username] == password:
            self.on_login_success(username)
        else:
            messagebox.showerror("Login Failed", "Invalid username or password")
            self.password_entry.delete(0, tk.END)
            self.password_entry.focus()

