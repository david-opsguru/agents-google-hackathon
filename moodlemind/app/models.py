"""Data models for MoodleMind AI Agent.

This module defines the core data structures used throughout the application
for representing course materials, student data, knowledge gaps, study plans,
practice tests, and exam history.
"""

from dataclasses import dataclass
from datetime import date
from typing import Optional


@dataclass
class CourseMetadata:
    """Metadata about a course and its materials.
    
    Attributes:
        course_id: Unique identifier for the course
        course_name: Human-readable name of the course
        pdf_files: List of PDF file paths available for the course
        file_count: Total number of PDF files
    """
    course_id: str
    course_name: str
    pdf_files: list[str]
    file_count: int


@dataclass
class Assignment:
    """Individual assignment data for a student.
    
    Attributes:
        assignment_id: Unique identifier for the assignment
        assignment_name: Name of the assignment
        topic: Topic or concept covered by the assignment
        grade: Points earned by the student
        max_grade: Maximum possible points
        feedback: Lecturer's feedback or comments
        date_submitted: Date when the assignment was submitted
    """
    assignment_id: str
    assignment_name: str
    topic: str
    grade: float
    max_grade: float
    feedback: str
    date_submitted: str


@dataclass
class AssignmentData:
    """Collection of assignment data for a student in a course.
    
    Attributes:
        student_id: Unique identifier for the student
        course_id: Unique identifier for the course
        assignments: List of Assignment objects
    """
    student_id: str
    course_id: str
    assignments: list[Assignment]


@dataclass
class KnowledgeGap:
    """Identified knowledge gap based on student performance.
    
    Attributes:
        topic: Topic or concept where the gap exists
        assignments: List of assignment IDs where the gap was identified
        points_lost: Total points lost on this topic
        total_points: Total points available for this topic
        percentage_lost: Percentage of points lost (0-100)
        exam_frequency: How frequently this topic appears in exams (0-1)
        severity_score: Calculated severity score for prioritization
        examples: Specific examples or feedback related to the gap
    """
    topic: str
    assignments: list[str]
    points_lost: float
    total_points: float
    percentage_lost: float
    exam_frequency: float
    severity_score: float
    examples: list[str]


@dataclass
class DailyTask:
    """Tasks and activities for a single day in a study plan.
    
    Attributes:
        day: Day number in the study plan (1-indexed)
        date: Actual calendar date
        tasks: List of specific tasks to complete
        time_allocation: Dictionary mapping activity types to hours
        focus_areas: List of topics to focus on this day
    """
    day: int
    date: date
    tasks: list[str]
    time_allocation: dict[str, float]
    focus_areas: list[str]


@dataclass
class StudyPlan:
    """Personalized study plan for exam preparation.
    
    Attributes:
        exam_date: Date of the exam
        total_days: Number of days until the exam
        daily_hours: Hours available for study each day
        daily_tasks: List of DailyTask objects for each day
        priority_topics: Topics prioritized based on knowledge gaps
    """
    exam_date: date
    total_days: int
    daily_hours: float
    daily_tasks: list[DailyTask]
    priority_topics: list[str]


@dataclass
class Question:
    """A single question in a practice test or historical exam.
    
    Attributes:
        question_id: Unique identifier for the question
        text: The question text
        question_type: Type of question (e.g., "multiple_choice", "short_answer")
        points: Points allocated to this question
        topic: Topic or concept the question covers
        difficulty: Difficulty level (e.g., "easy", "medium", "hard")
        source: Origin of the question ("historical" or "generated")
    """
    question_id: str
    text: str
    question_type: str
    points: int
    topic: str
    difficulty: str
    source: str


@dataclass
class PracticeTest:
    """A custom-generated practice test for a student.
    
    Attributes:
        test_id: Unique identifier for the test
        questions: List of Question objects
        total_points: Total points available in the test
        target_gaps: List of knowledge gap topics targeted by this test
        difficulty_distribution: Dictionary mapping difficulty levels to question counts
    """
    test_id: str
    questions: list[Question]
    total_points: int
    target_gaps: list[str]
    difficulty_distribution: dict[str, int]


@dataclass
class HistoricalExam:
    """A historical exam from the course.
    
    Attributes:
        exam_id: Unique identifier for the exam
        exam_date: Date when the exam was administered
        questions: List of Question objects from the exam
        topics_covered: List of topics covered in the exam
    """
    exam_id: str
    exam_date: str
    questions: list[Question]
    topics_covered: list[str]


@dataclass
class ExamHistory:
    """Collection of historical exams for a course.
    
    Attributes:
        course_id: Unique identifier for the course
        exams: List of HistoricalExam objects
    """
    course_id: str
    exams: list[HistoricalExam]
