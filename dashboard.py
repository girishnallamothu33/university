"""
Dashboard Module
Main dashboard screen with navigation and overview
"""

import tkinter as tk
from tkinter import ttk


class Dashboard:
    def __init__(self, root, user_data, show_profile_callback, show_courses_callback, logout_callback):
        self.root = root
        self.user_data = user_data
        self.show_profile = show_profile_callback
        self.show_courses = show_courses_callback
        self.logout = logout_callback
        self.frame = None
    
    def update_user(self, user_data):
        """Update user data"""
        self.user_data = user_data
    
    def show(self):
        """Display the dashboard"""
        # Main container frame
        self.frame = tk.Frame(self.root, bg="#f0f0f0")
        self.frame.pack(fill=tk.BOTH, expand=True)
        
        # Header bar
        header = tk.Frame(self.frame, bg="#2c3e50", height=60)
        header.pack(fill=tk.X)
        header.pack_propagate(False)
        
        # Header content
        header_content = tk.Frame(header, bg="#2c3e50")
        header_content.pack(fill=tk.BOTH, padx=20, pady=10)
        
        welcome_label = tk.Label(
            header_content,
            text=f"Welcome, {self.user_data['name']}!",
            font=("Arial", 18, "bold"),
            bg="#2c3e50",
            fg="#ffffff"
        )
        welcome_label.pack(side=tk.LEFT)
        
        logout_button = tk.Button(
            header_content,
            text="Logout",
            font=("Arial", 10),
            bg="#e74c3c",
            fg="#ffffff",
            activebackground="#c0392b",
            activeforeground="#ffffff",
            relief=tk.FLAT,
            cursor="hand2",
            command=self.logout,
            padx=15,
            pady=5
        )
        logout_button.pack(side=tk.RIGHT)
        
        # Main content area
        content_frame = tk.Frame(self.frame, bg="#f0f0f0")
        content_frame.pack(fill=tk.BOTH, expand=True, padx=30, pady=30)
        
        # Dashboard title
        dashboard_title = tk.Label(
            content_frame,
            text="Student Dashboard",
            font=("Arial", 24, "bold"),
            bg="#f0f0f0",
            fg="#2c3e50"
        )
        dashboard_title.pack(pady=(0, 30))
        
        # Quick stats cards
        stats_frame = tk.Frame(content_frame, bg="#f0f0f0")
        stats_frame.pack(fill=tk.X, pady=(0, 30))
        
        # Stat card 1 - Student ID
        card1 = self.create_stat_card(
            stats_frame,
            "Student ID",
            self.user_data['student_id'],
            "#3498db"
        )
        card1.pack(side=tk.LEFT, padx=10, fill=tk.BOTH, expand=True)
        
        # Stat card 2 - GPA
        card2 = self.create_stat_card(
            stats_frame,
            "GPA",
            self.user_data['gpa'],
            "#27ae60"
        )
        card2.pack(side=tk.LEFT, padx=10, fill=tk.BOTH, expand=True)
        
        # Stat card 3 - Year
        card3 = self.create_stat_card(
            stats_frame,
            "Year",
            self.user_data['year'],
            "#9b59b6"
        )
        card3.pack(side=tk.LEFT, padx=10, fill=tk.BOTH, expand=True)
        
        # Navigation section
        nav_title = tk.Label(
            content_frame,
            text="Quick Navigation",
            font=("Arial", 18, "bold"),
            bg="#f0f0f0",
            fg="#2c3e50"
        )
        nav_title.pack(pady=(20, 20))
        
        # Navigation buttons frame
        nav_frame = tk.Frame(content_frame, bg="#f0f0f0")
        nav_frame.pack(fill=tk.BOTH, expand=True)
        
        # Profile button
        profile_btn = self.create_nav_button(
            nav_frame,
            "👤\nView Profile",
            "Access your personal information and academic details",
            self.show_profile,
            "#3498db"
        )
        profile_btn.pack(side=tk.LEFT, padx=15, fill=tk.BOTH, expand=True)
        
        # Courses button
        courses_btn = self.create_nav_button(
            nav_frame,
            "📚\nMy Courses",
            "View enrolled courses and academic schedule",
            self.show_courses,
            "#27ae60"
        )
        courses_btn.pack(side=tk.LEFT, padx=15, fill=tk.BOTH, expand=True)
    
    def create_stat_card(self, parent, title, value, color):
        """Create a statistics card"""
        card = tk.Frame(parent, bg="#ffffff", relief=tk.FLAT, bd=1)
        
        # Top border
        border = tk.Frame(card, bg=color, height=4)
        border.pack(fill=tk.X)
        
        # Content
        content = tk.Frame(card, bg="#ffffff")
        content.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)
        
        title_label = tk.Label(
            content,
            text=title,
            font=("Arial", 11),
            bg="#ffffff",
            fg="#7f8c8d"
        )
        title_label.pack(anchor="w")
        
        value_label = tk.Label(
            content,
            text=value,
            font=("Arial", 24, "bold"),
            bg="#ffffff",
            fg=color
        )
        value_label.pack(anchor="w", pady=(5, 0))
        
        return card
    
    def create_nav_button(self, parent, title, description, command, color):
        """Create a navigation button card"""
        button_frame = tk.Frame(parent, bg="#ffffff", relief=tk.FLAT, cursor="hand2")
        button_frame.bind("<Button-1>", lambda e: command())
        
        # Hover effect
        def on_enter(e):
            button_frame.configure(bg="#f8f9fa")
            for widget in button_frame.winfo_children():
                if isinstance(widget, tk.Frame):
                    widget.configure(bg="#f8f9fa")
                elif isinstance(widget, tk.Label):
                    widget.configure(bg="#f8f9fa")
        
        def on_leave(e):
            button_frame.configure(bg="#ffffff")
            for widget in button_frame.winfo_children():
                if isinstance(widget, tk.Frame):
                    widget.configure(bg="#ffffff")
                elif isinstance(widget, tk.Label):
                    widget.configure(bg="#ffffff")
        
        button_frame.bind("<Enter>", on_enter)
        button_frame.bind("<Leave>", on_leave)
        
        # Content
        content = tk.Frame(button_frame, bg="#ffffff")
        content.pack(fill=tk.BOTH, expand=True, padx=30, pady=30)
        
        title_label = tk.Label(
            content,
            text=title,
            font=("Arial", 16, "bold"),
            bg="#ffffff",
            fg=color,
            justify=tk.CENTER
        )
        title_label.pack(pady=(0, 10))
        
        desc_label = tk.Label(
            content,
            text=description,
            font=("Arial", 10),
            bg="#ffffff",
            fg="#7f8c8d",
            wraplength=200,
            justify=tk.CENTER
        )
        desc_label.pack()
        
        return button_frame

