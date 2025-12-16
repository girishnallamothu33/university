"""
Courses Screen Module
Displays student course information
"""

import tkinter as tk
from tkinter import ttk


class CoursesScreen:
    def __init__(self, root, user_data, back_callback):
        self.root = root
        self.user_data = user_data
        self.back_callback = back_callback
        self.frame = None
        
        # Mock course data
        self.courses = [
            {
                "code": "CS101",
                "name": "Introduction to Computer Science",
                "instructor": "Dr. Smith",
                "credits": 3,
                "schedule": "Mon, Wed, Fri 10:00 AM - 11:00 AM",
                "room": "Building A, Room 201",
                "grade": "A"
            },
            {
                "code": "MATH201",
                "name": "Calculus II",
                "instructor": "Dr. Johnson",
                "credits": 4,
                "schedule": "Tue, Thu 2:00 PM - 4:00 PM",
                "room": "Building B, Room 305",
                "grade": "A-"
            },
            {
                "code": "ENG102",
                "name": "Advanced Writing",
                "instructor": "Prof. Williams",
                "credits": 3,
                "schedule": "Mon, Wed 1:00 PM - 2:30 PM",
                "room": "Building C, Room 150",
                "grade": "B+"
            },
            {
                "code": "PHYS202",
                "name": "Physics for Engineers",
                "instructor": "Dr. Brown",
                "credits": 4,
                "schedule": "Tue, Thu 9:00 AM - 11:00 AM",
                "room": "Building D, Room 410",
                "grade": "A"
            },
            {
                "code": "CS250",
                "name": "Data Structures and Algorithms",
                "instructor": "Dr. Davis",
                "credits": 3,
                "schedule": "Mon, Wed, Fri 2:00 PM - 3:00 PM",
                "room": "Building A, Room 301",
                "grade": "A"
            }
        ]
    
    def show(self):
        """Display the courses screen"""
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
            text="My Courses",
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
        
        # Summary card
        summary_card = tk.Frame(content_frame, bg="#3498db", relief=tk.FLAT)
        summary_card.pack(fill=tk.X, pady=(0, 20))
        
        summary_content = tk.Frame(summary_card, bg="#3498db")
        summary_content.pack(fill=tk.BOTH, padx=30, pady=20)
        
        total_courses = len(self.courses)
        total_credits = sum(course['credits'] for course in self.courses)
        
        summary_text = f"Total Courses: {total_courses} | Total Credits: {total_credits}"
        summary_label = tk.Label(
            summary_content,
            text=summary_text,
            font=("Arial", 14, "bold"),
            bg="#3498db",
            fg="#ffffff"
        )
        summary_label.pack()
        
        # Courses list container with scrollbar
        courses_container = tk.Frame(content_frame, bg="#f0f0f0")
        courses_container.pack(fill=tk.BOTH, expand=True)
        
        # Create canvas and scrollbar for scrolling
        canvas = tk.Canvas(courses_container, bg="#f0f0f0", highlightthickness=0)
        scrollbar = ttk.Scrollbar(courses_container, orient="vertical", command=canvas.yview)
        scrollable_frame = tk.Frame(canvas, bg="#f0f0f0")
        
        scrollable_frame.bind(
            "<Configure>",
            lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
        )
        
        canvas.create_window((0, 0), window=scrollable_frame, anchor="nw")
        canvas.configure(yscrollcommand=scrollbar.set)
        
        # Display courses
        for i, course in enumerate(self.courses):
            course_card = self.create_course_card(scrollable_frame, course)
            course_card.pack(fill=tk.X, pady=10)
        
        canvas.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")
    
    def create_course_card(self, parent, course):
        """Create a course information card"""
        card = tk.Frame(parent, bg="#ffffff", relief=tk.FLAT, bd=1)
        
        # Card content
        content = tk.Frame(card, bg="#ffffff")
        content.pack(fill=tk.BOTH, expand=True, padx=20, pady=15)
        
        # Top row: Course code and grade
        top_row = tk.Frame(content, bg="#ffffff")
        top_row.pack(fill=tk.X, pady=(0, 10))
        
        course_code_label = tk.Label(
            top_row,
            text=course['code'],
            font=("Arial", 16, "bold"),
            bg="#ffffff",
            fg="#2c3e50"
        )
        course_code_label.pack(side=tk.LEFT)
        
        grade_badge = tk.Label(
            top_row,
            text=f"Grade: {course['grade']}",
            font=("Arial", 11, "bold"),
            bg="#27ae60",
            fg="#ffffff",
            padx=10,
            pady=3
        )
        grade_badge.pack(side=tk.RIGHT)
        
        # Course name
        course_name_label = tk.Label(
            content,
            text=course['name'],
            font=("Arial", 13, "bold"),
            bg="#ffffff",
            fg="#34495e",
            anchor="w"
        )
        course_name_label.pack(fill=tk.X, pady=(0, 15))
        
        # Course details grid
        details_frame = tk.Frame(content, bg="#ffffff")
        details_frame.pack(fill=tk.X)
        
        details = [
            ("Instructor", course['instructor']),
            ("Credits", str(course['credits'])),
            ("Schedule", course['schedule']),
            ("Room", course['room'])
        ]
        
        for i, (label, value) in enumerate(details):
            detail_frame = tk.Frame(details_frame, bg="#ffffff")
            detail_frame.grid(row=i//2, column=i%2, sticky="w", padx=(0, 30), pady=8)
            
            detail_label = tk.Label(
                detail_frame,
                text=f"{label}:",
                font=("Arial", 10, "bold"),
                bg="#ffffff",
                fg="#7f8c8d"
            )
            detail_label.pack(side=tk.LEFT)
            
            detail_value = tk.Label(
                detail_frame,
                text=value,
                font=("Arial", 10),
                bg="#ffffff",
                fg="#2c3e50"
            )
            detail_value.pack(side=tk.LEFT, padx=(5, 0))
        
        return card

