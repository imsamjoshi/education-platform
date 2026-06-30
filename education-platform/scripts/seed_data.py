"""
Seeds the database with sample data for local development/demo purposes.

Usage:
    python scripts/seed_data.py
"""

import os
import sys

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from app import create_app, db
from app.models.user import User, UserRole
from app.models.course import Course
from app.models.lesson import Lesson
from app.models.enrollment import Enrollment


def seed():
    app = create_app("development")
    with app.app_context():
        db.drop_all()
        db.create_all()

        instructor = User(
            full_name="Dr. Asha Mehta", email="asha.mehta@example.com", role=UserRole.INSTRUCTOR
        )
        instructor.set_password("Teach1234")

        student = User(
            full_name="Rohan Kulkarni", email="rohan.k@example.com", role=UserRole.STUDENT
        )
        student.set_password("Learn1234")

        admin = User(full_name="Platform Admin", email="admin@example.com", role=UserRole.ADMIN)
        admin.set_password("Admin1234")

        db.session.add_all([instructor, student, admin])
        db.session.commit()

        course = Course(
            title="Python Programming Fundamentals",
            description="A beginner-friendly course covering core Python concepts, "
                         "data structures, and object-oriented programming.",
            category="Programming",
            price=0.0,
            is_published=True,
            instructor_id=instructor.id,
        )
        db.session.add(course)
        db.session.commit()

        lessons = [
            Lesson(course_id=course.id, title="Introduction to Python",
                   content="Overview of Python syntax and the interactive interpreter.",
                   duration_minutes=15, order_index=0),
            Lesson(course_id=course.id, title="Variables and Data Types",
                   content="Numbers, strings, lists, dictionaries, and tuples.",
                   duration_minutes=20, order_index=1),
            Lesson(course_id=course.id, title="Control Flow",
                   content="if/else statements, loops, and comprehensions.",
                   duration_minutes=25, order_index=2),
            Lesson(course_id=course.id, title="Functions and Modules",
                   content="Defining reusable functions and organizing code into modules.",
                   duration_minutes=20, order_index=3),
        ]
        db.session.add_all(lessons)
        db.session.commit()

        enrollment = Enrollment(student_id=student.id, course_id=course.id, progress_percent=25.0)
        db.session.add(enrollment)
        db.session.commit()

        print("Database seeded successfully.")
        print(f"Instructor login: asha.mehta@example.com / Teach1234")
        print(f"Student login:    rohan.k@example.com / Learn1234")
        print(f"Admin login:      admin@example.com / Admin1234")


if __name__ == "__main__":
    seed()
