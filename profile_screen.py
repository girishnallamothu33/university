"""
Profile Screen Module
Displays student profile information
"""

import tkinter as tk
from tkinter import ttk


class ProfileScreen:
    def __init__(self, root, user_data, back_callback):
        self.root = root
        self.user_data = user_data
        self.back_callback = back_callback
        self.frame = None
    
    def update_user(self, user_data):
        """Update user data"""
        self.user_data = user_data
    
    def show(self):
        """Display the profile screen"""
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
        
        title_label = tk.Label(
            header_content,
            text="Student Profile",
            font=("Arial", 18, "bold"),
            bg="#2c3e50",
            fg="#ffffff"
        )
        title_label.pack(side=tk.LEFT)
        
        back_button = tk.Button(
            header_content,
            text="← Back to Dashboard",
            font=("Arial", 10),
            bg="#34495e",
            fg="#ffffff",
            activebackground="#2c3e50",
            activeforeground="#ffffff",
            relief=tk.FLAT,
            cursor="hand2",
            command=self.back_callback,
            padx=15,
            pady=5
        )
        back_button.pack(side=tk.RIGHT)
        
        # Main content area
        content_frame = tk.Frame(self.frame, bg="#f0f0f0")
        content_frame.pack(fill=tk.BOTH, expand=True, padx=30, pady=30)
        
        # Profile card
        profile_card = tk.Frame(content_frame, bg="#ffffff", relief=tk.FLAT)
        profile_card.pack(fill=tk.BOTH, expand=True)
        
        # Profile header
        profile_header = tk.Frame(profile_card, bg="#3498db", height=150)
        profile_header.pack(fill=tk.X)
        profile_header.pack_propagate(False)
        
        header_content_inner = tk.Frame(profile_header, bg="#3498db")
        header_content_inner.pack(fill=tk.BOTH, padx=40, pady=30)
        
        # Avatar circle (simulated)
        avatar_frame = tk.Frame(header_content_inner, bg="#2980b9", width=100, height=100)
        avatar_frame.pack(side=tk.LEFT)
        avatar_frame.pack_propagate(False)
        
        avatar_label = tk.Label(
            avatar_frame,
            text=self.user_data['name'][0].upper(),
            font=("Arial", 36, "bold"),
            bg="#2980b9",
            fg="#ffffff"
        )
        avatar_label.pack(expand=True)
        
        # Name and title
        name_frame = tk.Frame(header_content_inner, bg="#3498db")
        name_frame.pack(side=tk.LEFT, padx=20, fill=tk.Y)
        
        name_label = tk.Label(
            name_frame,
            text=self.user_data['name'],
            font=("Arial", 24, "bold"),
            bg="#3498db",
            fg="#ffffff"
        )
        name_label.pack(anchor="w")
        
        student_id_label = tk.Label(
            name_frame,
            text=f"Student ID: {self.user_data['student_id']}",
            font=("Arial", 12),
            bg="#3498db",
            fg="#ecf0f1"
        )
        student_id_label.pack(anchor="w", pady=(5, 0))
        
        # Profile details section
        details_frame = tk.Frame(profile_card, bg="#ffffff")
        details_frame.pack(fill=tk.BOTH, expand=True, padx=40, pady=30)
        
        # Section title
        section_title = tk.Label(
            details_frame,
            text="Personal Information",
            font=("Arial", 18, "bold"),
            bg="#ffffff",
            fg="#2c3e50"
        )
        section_title.pack(anchor="w", pady=(0, 20))
        
        # Information fields
        info_items = [
            ("Full Name", self.user_data['name']),
            ("Student ID", self.user_data['student_id']),
            ("Email", self.user_data['email']),
            ("Major", self.user_data['major']),
            ("Year", self.user_data['year']),
            ("GPA", self.user_data['gpa'])
        ]
        
        for label, value in info_items:
            item_frame = tk.Frame(details_frame, bg="#ffffff")
            item_frame.pack(fill=tk.X, pady=12)
            
            label_widget = tk.Label(
                item_frame,
                text=f"{label}:",
                font=("Arial", 11, "bold"),
                bg="#ffffff",
                fg="#7f8c8d",
                width=15,
                anchor="w"
            )
            label_widget.pack(side=tk.LEFT)
            
            value_widget = tk.Label(
                item_frame,
                text=value,
                font=("Arial", 11),
                bg="#ffffff",
                fg="#2c3e50",
                anchor="w"
            )
            value_widget.pack(side=tk.LEFT, padx=(10, 0))
            
            # Separator line
            separator = tk.Frame(item_frame, bg="#ecf0f1", height=1)
            separator.pack(fill=tk.X, pady=(8, 0), side=tk.BOTTOM)

