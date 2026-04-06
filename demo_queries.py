import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'lms.settings')
django.setup()

from django.db import connection, reset_queries
from courses.models import Course


def show_n_plus_one():
    reset_queries()

    courses = Course.objects.all()

    for course in courses:
        instructor_name = course.instructor.username
        lesson_count = course.lessons.count()
        print(course.title, instructor_name, lesson_count)

    print(f"N+1 query count: {len(connection.queries)}")


def show_optimized():
    reset_queries()

    courses = Course.objects.select_related('instructor').prefetch_related('lessons')

    for course in courses:
        instructor_name = course.instructor.username
        lesson_count = course.lessons.all().count()
        print(course.title, instructor_name, lesson_count)

    print(f"Optimized query count: {len(connection.queries)}")


if __name__ == "__main__":
    print("=== N+1 Demo ===")
    show_n_plus_one()
    print("\n=== Optimized Demo ===")
    show_optimized()