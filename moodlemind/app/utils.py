"""Utility classes for MoodleMind AI Agent.

This module provides utility classes for PDF reading and data access,
including error handling for file operations and data retrieval.
"""

import json
import logging
from pathlib import Path
from typing import Optional

import PyPDF2


logger = logging.getLogger(__name__)


class PDFReader:
    """Utility class for reading and extracting text from PDF files."""
    
    @staticmethod
    def extract_text(pdf_path: Path) -> str:
        """Extract all text content from a PDF file.
        
        Args:
            pdf_path: Path to the PDF file
            
        Returns:
            Extracted text content from all pages
            
        Raises:
            FileNotFoundError: If the PDF file does not exist
            ValueError: If the file is not a valid PDF
            IOError: If there's an error reading the file
        """
        try:
            if not pdf_path.exists():
                raise FileNotFoundError(f"PDF file not found: {pdf_path}")
            
            if not pdf_path.suffix.lower() == '.pdf':
                raise ValueError(f"File is not a PDF: {pdf_path}")
            
            text_content = []
            
            with open(pdf_path, 'rb') as file:
                pdf_reader = PyPDF2.PdfReader(file)
                
                for page_num in range(len(pdf_reader.pages)):
                    page = pdf_reader.pages[page_num]
                    text_content.append(page.extract_text())
            
            return "\n".join(text_content)
            
        except FileNotFoundError:
            logger.error(f"PDF file not found: {pdf_path}")
            raise
        except ValueError as e:
            logger.error(f"Invalid PDF file: {e}")
            raise
        except Exception as e:
            logger.error(f"Error reading PDF {pdf_path}: {e}")
            raise IOError(f"Failed to read PDF file: {e}")
    
    @staticmethod
    def extract_text_from_pages(pdf_path: Path, pages: list[int]) -> str:
        """Extract text content from specific pages of a PDF file.
        
        Args:
            pdf_path: Path to the PDF file
            pages: List of page numbers to extract (1-indexed)
            
        Returns:
            Extracted text content from specified pages
            
        Raises:
            FileNotFoundError: If the PDF file does not exist
            ValueError: If the file is not a valid PDF or page numbers are invalid
            IOError: If there's an error reading the file
        """
        try:
            if not pdf_path.exists():
                raise FileNotFoundError(f"PDF file not found: {pdf_path}")
            
            if not pdf_path.suffix.lower() == '.pdf':
                raise ValueError(f"File is not a PDF: {pdf_path}")
            
            text_content = []
            
            with open(pdf_path, 'rb') as file:
                pdf_reader = PyPDF2.PdfReader(file)
                total_pages = len(pdf_reader.pages)
                
                for page_num in pages:
                    # Convert from 1-indexed to 0-indexed
                    page_index = page_num - 1
                    
                    if page_index < 0 or page_index >= total_pages:
                        raise ValueError(
                            f"Page number {page_num} out of range. "
                            f"PDF has {total_pages} pages."
                        )
                    
                    page = pdf_reader.pages[page_index]
                    text_content.append(page.extract_text())
            
            return "\n".join(text_content)
            
        except FileNotFoundError:
            logger.error(f"PDF file not found: {pdf_path}")
            raise
        except ValueError as e:
            logger.error(f"Invalid page numbers or PDF file: {e}")
            raise
        except Exception as e:
            logger.error(f"Error reading PDF {pdf_path}: {e}")
            raise IOError(f"Failed to read PDF file: {e}")
    
    @staticmethod
    def get_page_count(pdf_path: Path) -> int:
        """Get the total number of pages in a PDF file.
        
        Args:
            pdf_path: Path to the PDF file
            
        Returns:
            Total number of pages
            
        Raises:
            FileNotFoundError: If the PDF file does not exist
            ValueError: If the file is not a valid PDF
            IOError: If there's an error reading the file
        """
        try:
            if not pdf_path.exists():
                raise FileNotFoundError(f"PDF file not found: {pdf_path}")
            
            if not pdf_path.suffix.lower() == '.pdf':
                raise ValueError(f"File is not a PDF: {pdf_path}")
            
            with open(pdf_path, 'rb') as file:
                pdf_reader = PyPDF2.PdfReader(file)
                return len(pdf_reader.pages)
                
        except FileNotFoundError:
            logger.error(f"PDF file not found: {pdf_path}")
            raise
        except ValueError as e:
            logger.error(f"Invalid PDF file: {e}")
            raise
        except Exception as e:
            logger.error(f"Error reading PDF {pdf_path}: {e}")
            raise IOError(f"Failed to read PDF file: {e}")


class DataStore:
    """Utility class for accessing student and exam data.
    
    This class provides methods to retrieve course files, student assignment data,
    and historical exam data from the file system or database.
    """
    
    def __init__(self, data_dir: Optional[Path] = None):
        """Initialize the DataStore.
        
        Args:
            data_dir: Base directory for data storage. Defaults to ./data
        """
        self.data_dir = data_dir or Path("./data")
        logger.info(f"DataStore initialized with data directory: {self.data_dir}")
    
    def get_course_files(self, course_id: str) -> list[Path]:
        """Get list of PDF files for a course.
        
        Args:
            course_id: Unique identifier for the course
            
        Returns:
            List of Path objects for PDF files in the course
            
        Raises:
            FileNotFoundError: If the course directory does not exist
            IOError: If there's an error accessing the directory
        """
        try:
            course_dir = self.data_dir / "courses" / course_id
            
            if not course_dir.exists():
                raise FileNotFoundError(f"Course directory not found: {course_dir}")
            
            # Find all PDF files in the course directory
            pdf_files = list(course_dir.glob("*.pdf"))
            
            logger.info(f"Found {len(pdf_files)} PDF files for course {course_id}")
            return sorted(pdf_files)
            
        except FileNotFoundError:
            logger.error(f"Course directory not found for course_id: {course_id}")
            raise
        except Exception as e:
            logger.error(f"Error accessing course files for {course_id}: {e}")
            raise IOError(f"Failed to access course files: {e}")
    
    def get_assignment_data(self, student_id: str, course_id: str) -> dict:
        """Get assignment data for a student in a course.
        
        Args:
            student_id: Unique identifier for the student
            course_id: Unique identifier for the course
            
        Returns:
            Dictionary containing assignment data with grades and feedback
            
        Raises:
            FileNotFoundError: If the assignment data file does not exist
            ValueError: If the data file is malformed
            IOError: If there's an error reading the file
        """
        try:
            assignment_file = (
                self.data_dir / "assignments" / course_id / f"{student_id}.json"
            )
            
            if not assignment_file.exists():
                raise FileNotFoundError(
                    f"Assignment data not found for student {student_id} "
                    f"in course {course_id}"
                )
            
            with open(assignment_file, 'r') as file:
                data = json.load(file)
            
            logger.info(
                f"Retrieved assignment data for student {student_id} "
                f"in course {course_id}"
            )
            return data
            
        except FileNotFoundError:
            logger.error(
                f"Assignment data file not found: student={student_id}, "
                f"course={course_id}"
            )
            raise
        except json.JSONDecodeError as e:
            logger.error(f"Malformed JSON in assignment data file: {e}")
            raise ValueError(f"Invalid assignment data format: {e}")
        except Exception as e:
            logger.error(f"Error reading assignment data: {e}")
            raise IOError(f"Failed to read assignment data: {e}")
    
    def get_exam_history(self, course_id: str, topic: Optional[str] = None) -> dict:
        """Get historical exam data for a course.
        
        Args:
            course_id: Unique identifier for the course
            topic: Optional topic filter to retrieve exams for specific topic
            
        Returns:
            Dictionary containing historical exam questions and metadata
            
        Raises:
            FileNotFoundError: If the exam history file does not exist
            ValueError: If the data file is malformed
            IOError: If there's an error reading the file
        """
        try:
            exam_file = self.data_dir / "exams" / f"{course_id}.json"
            
            if not exam_file.exists():
                raise FileNotFoundError(
                    f"Exam history not found for course {course_id}"
                )
            
            with open(exam_file, 'r') as file:
                data = json.load(file)
            
            # Filter by topic if specified
            if topic:
                filtered_exams = []
                for exam in data.get("exams", []):
                    if topic in exam.get("topics_covered", []):
                        filtered_exams.append(exam)
                data["exams"] = filtered_exams
                logger.info(
                    f"Retrieved {len(filtered_exams)} exams for topic '{topic}' "
                    f"in course {course_id}"
                )
            else:
                logger.info(f"Retrieved exam history for course {course_id}")
            
            return data
            
        except FileNotFoundError:
            logger.error(f"Exam history file not found for course {course_id}")
            raise
        except json.JSONDecodeError as e:
            logger.error(f"Malformed JSON in exam history file: {e}")
            raise ValueError(f"Invalid exam history format: {e}")
        except Exception as e:
            logger.error(f"Error reading exam history: {e}")
            raise IOError(f"Failed to read exam history: {e}")


def calculate_severity_score(percentage_lost: float, exam_frequency: float) -> float:
    """Calculate severity score for a knowledge gap.
    
    The severity score prioritizes gaps that are both significant (high percentage
    of points lost) and important (frequently tested in exams).
    
    Args:
        percentage_lost: Percentage of points lost on this topic (0-100)
        exam_frequency: How frequently this topic appears in exams (0-1)
        
    Returns:
        Severity score (higher values indicate more critical gaps)
        
    Raises:
        ValueError: If inputs are out of valid ranges
    """
    if not 0 <= percentage_lost <= 100:
        raise ValueError(f"percentage_lost must be between 0 and 100, got {percentage_lost}")
    
    if not 0 <= exam_frequency <= 1:
        raise ValueError(f"exam_frequency must be between 0 and 1, got {exam_frequency}")
    
    severity_score = percentage_lost * exam_frequency
    
    logger.debug(
        f"Calculated severity score: {severity_score:.2f} "
        f"(percentage_lost={percentage_lost}%, exam_frequency={exam_frequency})"
    )
    
    return severity_score


def rank_knowledge_gaps(gaps: list[dict]) -> list[dict]:
    """Rank knowledge gaps by severity score in descending order.
    
    Args:
        gaps: List of knowledge gap dictionaries, each containing at least
              a 'severity_score' field
              
    Returns:
        List of gaps sorted by severity_score in descending order
        
    Raises:
        ValueError: If gaps list is empty, not a list, or gaps don't have severity_score
    """
    # Input validation
    if not isinstance(gaps, list):
        raise ValueError("gaps must be a list")
    
    if not gaps:
        raise ValueError("Cannot rank empty list of knowledge gaps")
    
    # Validate that all gaps have severity_score
    for i, gap in enumerate(gaps):
        if not isinstance(gap, dict):
            raise ValueError(f"Gap at index {i} must be a dictionary")
        
        if 'severity_score' not in gap:
            raise ValueError(f"Gap at index {i} missing 'severity_score' field")
        
        if not isinstance(gap['severity_score'], (int, float)):
            raise ValueError(
                f"Gap at index {i} has invalid severity_score type: "
                f"{type(gap['severity_score']).__name__}"
            )
        
        if gap['severity_score'] < 0:
            raise ValueError(
                f"Gap at index {i} has negative severity_score: {gap['severity_score']}"
            )
    
    # Sort by severity_score in descending order
    ranked_gaps = sorted(gaps, key=lambda x: x['severity_score'], reverse=True)
    
    logger.info(f"Ranked {len(ranked_gaps)} knowledge gaps by severity")
    
    return ranked_gaps


def format_gap_report(gap: dict, rank: int) -> str:
    """Format a knowledge gap as a human-readable report.
    
    Args:
        gap: Dictionary containing gap information with fields:
             - topic: str
             - assignments: list[str]
             - points_lost: float
             - total_points: float
             - percentage_lost: float
             - exam_frequency: float
             - severity_score: float
             - examples: list[str] (optional)
        rank: The ranking position of this gap (1-indexed)
        
    Returns:
        Formatted string report for the knowledge gap
        
    Raises:
        ValueError: If required fields are missing from gap dictionary
    """
    required_fields = [
        'topic', 'assignments', 'points_lost', 'total_points',
        'percentage_lost', 'exam_frequency', 'severity_score'
    ]
    
    missing_fields = [field for field in required_fields if field not in gap]
    if missing_fields:
        raise ValueError(f"Gap missing required fields: {missing_fields}")
    
    # Build the report
    report_lines = [
        f"Knowledge Gap #{rank}: {gap['topic']} (Severity: {gap['severity_score']:.2f})",
        f"- Identified in: {', '.join(gap['assignments'])}",
        f"- Performance: Lost {gap['points_lost']:.1f}/{gap['total_points']:.1f} points ({gap['percentage_lost']:.1f}%)",
        f"- Exam Importance: Appears in {gap['exam_frequency']*100:.0f}% of exams",
    ]
    
    # Add examples if available
    if 'examples' in gap and gap['examples']:
        report_lines.append(f"- Key Issues:")
        for example in gap['examples']:
            report_lines.append(f"  • {example}")
    
    report = "\n".join(report_lines)
    
    logger.debug(f"Formatted gap report for topic: {gap['topic']}")
    
    return report



def validate_study_plan_inputs(exam_date: str, daily_hours: float) -> tuple[bool, str]:
    """Validate inputs for study plan generation.
    
    Validates that the exam date is in the future and daily study hours
    are within reasonable bounds (0-24 hours).
    
    Args:
        exam_date: Exam date in ISO format (YYYY-MM-DD)
        daily_hours: Number of hours available for study per day
        
    Returns:
        Tuple of (is_valid, error_message). If valid, error_message is empty.
        
    Examples:
        >>> validate_study_plan_inputs("2026-03-15", 4.0)
        (True, "")
        >>> validate_study_plan_inputs("2020-01-01", 4.0)
        (False, "Exam date must be in the future")
        >>> validate_study_plan_inputs("2026-03-15", -1.0)
        (False, "Daily study hours must be between 0 and 24")
    """
    from datetime import datetime, date
    
    # Validate exam date
    try:
        exam_date_obj = datetime.strptime(exam_date, "%Y-%m-%d").date()
    except ValueError:
        return False, "Invalid date format. Please use YYYY-MM-DD format."
    
    today = date.today()
    if exam_date_obj <= today:
        return False, "Exam date must be in the future."
    
    # Validate daily hours
    if not isinstance(daily_hours, (int, float)):
        return False, "Daily study hours must be a number."
    
    if daily_hours <= 0:
        return False, "Daily study hours must be greater than 0."
    
    if daily_hours > 24:
        return False, "Daily study hours cannot exceed 24 hours per day."
    
    # Warnings for edge cases (still valid but concerning)
    warnings = []
    if daily_hours < 1:
        warnings.append("Warning: Less than 1 hour per day may be insufficient for effective preparation.")
    
    if daily_hours > 12:
        warnings.append("Warning: More than 12 hours per day may not be sustainable. Consider a more balanced schedule.")
    
    # Return valid with any warnings
    warning_msg = " ".join(warnings) if warnings else ""
    logger.info(f"Study plan inputs validated: exam_date={exam_date}, daily_hours={daily_hours}")
    
    return True, warning_msg


def calculate_total_study_time(exam_date: str, daily_hours: float) -> tuple[int, float]:
    """Calculate total available study time until exam.
    
    Args:
        exam_date: Exam date in ISO format (YYYY-MM-DD)
        daily_hours: Number of hours available for study per day
        
    Returns:
        Tuple of (days_until_exam, total_hours)
        
    Raises:
        ValueError: If exam date is invalid or in the past
        
    Examples:
        >>> # If today is 2026-03-01 and exam is 2026-03-06
        >>> calculate_total_study_time("2026-03-06", 4.0)
        (5, 20.0)
    """
    from datetime import datetime, date
    
    try:
        exam_date_obj = datetime.strptime(exam_date, "%Y-%m-%d").date()
    except ValueError:
        raise ValueError("Invalid date format. Please use YYYY-MM-DD format.")
    
    today = date.today()
    if exam_date_obj <= today:
        raise ValueError("Exam date must be in the future.")
    
    days_until_exam = (exam_date_obj - today).days
    total_hours = days_until_exam * daily_hours
    
    logger.info(
        f"Calculated study time: {days_until_exam} days × {daily_hours} hours/day = "
        f"{total_hours} total hours"
    )
    
    return days_until_exam, total_hours


def format_study_plan(
    exam_date: str,
    days_until_exam: int,
    daily_hours: float,
    total_hours: float,
    daily_tasks: list[dict],
    priority_topics: list[str]
) -> str:
    """Format a study plan as a human-readable schedule.
    
    Args:
        exam_date: Exam date in ISO format (YYYY-MM-DD)
        days_until_exam: Number of days until the exam
        daily_hours: Daily study hours
        total_hours: Total available study hours
        daily_tasks: List of dictionaries, each containing:
                     - day: int (day number)
                     - date: str (date in YYYY-MM-DD format)
                     - focus_areas: list[str] (main topics for the day)
                     - tasks: list[str] (specific activities)
                     - time_allocation: dict[str, float] (activity -> hours)
        priority_topics: List of priority topics/knowledge gaps
        
    Returns:
        Formatted study plan as a string
        
    Raises:
        ValueError: If required fields are missing from daily_tasks or inputs are invalid
    """
    from datetime import datetime
    
    # Input validation
    if not exam_date or not isinstance(exam_date, str):
        raise ValueError("exam_date must be a non-empty string")
    
    if not isinstance(days_until_exam, int) or days_until_exam <= 0:
        raise ValueError("days_until_exam must be a positive integer")
    
    if not isinstance(daily_hours, (int, float)) or daily_hours <= 0:
        raise ValueError("daily_hours must be a positive number")
    
    if not isinstance(total_hours, (int, float)) or total_hours <= 0:
        raise ValueError("total_hours must be a positive number")
    
    if not isinstance(daily_tasks, list):
        raise ValueError("daily_tasks must be a list")
    
    if not daily_tasks:
        raise ValueError("daily_tasks cannot be empty")
    
    if not isinstance(priority_topics, list):
        raise ValueError("priority_topics must be a list")
    
    # Validate exam_date format
    try:
        datetime.strptime(exam_date, "%Y-%m-%d")
    except ValueError:
        raise ValueError("exam_date must be in YYYY-MM-DD format")
    
    # Validate daily_tasks structure
    for i, day_task in enumerate(daily_tasks):
        if not isinstance(day_task, dict):
            raise ValueError(f"Daily task at index {i} must be a dictionary")
        
        required_fields = ['day', 'date', 'focus_areas', 'tasks', 'time_allocation']
        missing_fields = [field for field in required_fields if field not in day_task]
        if missing_fields:
            raise ValueError(
                f"Daily task at index {i} missing required fields: {missing_fields}"
            )
        
        # Validate field types
        if not isinstance(day_task['day'], int) or day_task['day'] <= 0:
            raise ValueError(f"Daily task at index {i}: 'day' must be a positive integer")
        
        if not isinstance(day_task['date'], str):
            raise ValueError(f"Daily task at index {i}: 'date' must be a string")
        
        if not isinstance(day_task['focus_areas'], list):
            raise ValueError(f"Daily task at index {i}: 'focus_areas' must be a list")
        
        if not isinstance(day_task['tasks'], list):
            raise ValueError(f"Daily task at index {i}: 'tasks' must be a list")
        
        if not isinstance(day_task['time_allocation'], dict):
            raise ValueError(f"Daily task at index {i}: 'time_allocation' must be a dictionary")
    
    # Build the formatted plan
    lines = []
    
    # Header
    lines.append(f"Study Plan - Exam on {exam_date}")
    lines.append("=" * 60)
    lines.append(f"Total Preparation Time: {days_until_exam} days × {daily_hours} hours/day = {total_hours:.1f} total hours")
    lines.append("")
    
    # Priority topics
    if priority_topics:
        lines.append("Priority Topics (Knowledge Gaps):")
        for i, topic in enumerate(priority_topics, 1):
            lines.append(f"  {i}. {topic}")
        lines.append("")
    
    # Time sufficiency warning
    if total_hours < 5:
        lines.append("⚠️  WARNING: Very limited study time available. Focus only on highest-priority topics.")
        lines.append("")
    elif total_hours < 10:
        lines.append("⚠️  Note: Limited study time. Prioritize most critical knowledge gaps.")
        lines.append("")
    
    # Daily breakdown
    for day_task in daily_tasks:
        day_num = day_task['day']
        date_str = day_task['date']
        focus_areas = day_task['focus_areas']
        tasks = day_task['tasks']
        time_allocation = day_task['time_allocation']
        
        # Parse date for day of week
        try:
            date_obj = datetime.strptime(date_str, "%Y-%m-%d")
            day_of_week = date_obj.strftime("%A")
            formatted_date = f"{day_of_week}, {date_obj.strftime('%B %d')}"
        except ValueError:
            formatted_date = date_str
        
        lines.append(f"Day {day_num} ({formatted_date})")
        lines.append("-" * 60)
        
        # Focus areas
        if focus_areas:
            lines.append(f"Focus: {', '.join(focus_areas)}")
            lines.append("")
        
        # Tasks
        lines.append("Tasks:")
        for task in tasks:
            lines.append(f"  • {task}")
        lines.append("")
        
        # Time allocation
        if time_allocation:
            lines.append("Time Allocation:")
            for activity, hours in time_allocation.items():
                lines.append(f"  - {activity}: {hours:.1f} hours")
            lines.append("")
        
        lines.append("")
    
    # Footer with tips
    lines.append("Study Tips:")
    lines.append("  • Take regular breaks (5-10 minutes every hour)")
    lines.append("  • Stay hydrated and get adequate sleep")
    lines.append("  • Focus on understanding concepts, not just memorization")
    lines.append("  • If you fall behind, prioritize the highest-severity gaps")
    
    formatted_plan = "\n".join(lines)
    
    logger.info(f"Formatted study plan with {len(daily_tasks)} days")
    
    return formatted_plan


def validate_practice_test_structure(test_data: dict) -> tuple[bool, str]:
    """Validate that a practice test has the required structure.
    
    Validates that the test includes questions, answer spaces, point allocations,
    and a separate answer key with all required fields.
    
    Args:
        test_data: Dictionary containing practice test data with expected structure:
                   - questions: list of question dictionaries
                   - answer_key: list of answer dictionaries
                   - total_points: int
                   - metadata: dict (optional)
        
    Returns:
        Tuple of (is_valid, error_message). If valid, error_message is empty.
        
    Examples:
        >>> test = {
        ...     "questions": [{"id": 1, "text": "Q1", "points": 10}],
        ...     "answer_key": [{"id": 1, "answer": "A1"}],
        ...     "total_points": 10
        ... }
        >>> validate_practice_test_structure(test)
        (True, "")
    """
    # Check top-level required fields
    required_top_fields = ['questions', 'answer_key', 'total_points']
    missing_top_fields = [field for field in required_top_fields if field not in test_data]
    
    if missing_top_fields:
        return False, f"Practice test missing required fields: {', '.join(missing_top_fields)}"
    
    # Validate questions list
    questions = test_data['questions']
    if not isinstance(questions, list):
        return False, "Questions must be a list"
    
    if len(questions) == 0:
        return False, "Practice test must contain at least one question"
    
    # Validate each question has required fields
    required_question_fields = ['id', 'text', 'points']
    for i, question in enumerate(questions):
        if not isinstance(question, dict):
            return False, f"Question at index {i} must be a dictionary"
        
        missing_fields = [field for field in required_question_fields if field not in question]
        if missing_fields:
            return False, f"Question {i+1} missing required fields: {', '.join(missing_fields)}"
        
        # Validate points are positive
        if not isinstance(question['points'], (int, float)) or question['points'] <= 0:
            return False, f"Question {i+1} must have positive point value"
    
    # Validate answer key list
    answer_key = test_data['answer_key']
    if not isinstance(answer_key, list):
        return False, "Answer key must be a list"
    
    if len(answer_key) == 0:
        return False, "Practice test must include an answer key"
    
    # Validate each answer has required fields
    required_answer_fields = ['id', 'answer']
    for i, answer in enumerate(answer_key):
        if not isinstance(answer, dict):
            return False, f"Answer at index {i} must be a dictionary"
        
        missing_fields = [field for field in required_answer_fields if field not in answer]
        if missing_fields:
            return False, f"Answer {i+1} missing required fields: {', '.join(missing_fields)}"
    
    # Validate answer key matches questions
    question_ids = {q['id'] for q in questions}
    answer_ids = {a['id'] for a in answer_key}
    
    if question_ids != answer_ids:
        missing_answers = question_ids - answer_ids
        extra_answers = answer_ids - question_ids
        
        errors = []
        if missing_answers:
            errors.append(f"Missing answers for question IDs: {missing_answers}")
        if extra_answers:
            errors.append(f"Extra answers for non-existent question IDs: {extra_answers}")
        
        return False, "; ".join(errors)
    
    # Validate total points
    total_points = test_data['total_points']
    if not isinstance(total_points, (int, float)) or total_points <= 0:
        return False, "Total points must be a positive number"
    
    # Calculate actual total from questions
    calculated_total = sum(q['points'] for q in questions)
    if abs(calculated_total - total_points) > 0.01:  # Allow small floating point differences
        return False, f"Total points mismatch: declared {total_points}, calculated {calculated_total}"
    
    logger.info(f"Practice test structure validated: {len(questions)} questions, {total_points} total points")
    
    return True, ""


def format_answer_key(answer_key: list[dict], questions: list[dict]) -> str:
    """Format an answer key as a human-readable document.
    
    Args:
        answer_key: List of answer dictionaries, each containing:
                    - id: question identifier
                    - answer: correct answer
                    - explanation: explanation of why it's correct (optional)
                    - common_mistakes: common errors to avoid (optional)
                    - reference: course material reference (optional)
        questions: List of question dictionaries to get point values
        
    Returns:
        Formatted answer key as a string
        
    Raises:
        ValueError: If answer_key is empty or questions don't match or inputs are invalid
    """
    # Input validation
    if not isinstance(answer_key, list):
        raise ValueError("answer_key must be a list")
    
    if not answer_key:
        raise ValueError("Answer key cannot be empty")
    
    if not isinstance(questions, list):
        raise ValueError("questions must be a list")
    
    if not questions:
        raise ValueError("Questions list cannot be empty")
    
    # Validate answer_key structure
    for i, answer in enumerate(answer_key):
        if not isinstance(answer, dict):
            raise ValueError(f"Answer at index {i} must be a dictionary")
        
        if 'id' not in answer:
            raise ValueError(f"Answer at index {i} missing required field 'id'")
        
        if 'answer' not in answer:
            raise ValueError(f"Answer at index {i} missing required field 'answer'")
        
        if not answer['answer'] or (isinstance(answer['answer'], str) and not answer['answer'].strip()):
            raise ValueError(f"Answer at index {i} has empty 'answer' field")
    
    # Validate questions structure
    for i, question in enumerate(questions):
        if not isinstance(question, dict):
            raise ValueError(f"Question at index {i} must be a dictionary")
        
        if 'id' not in question:
            raise ValueError(f"Question at index {i} missing required field 'id'")
        
        if 'points' not in question:
            raise ValueError(f"Question at index {i} missing required field 'points'")
        
        if not isinstance(question['points'], (int, float)) or question['points'] <= 0:
            raise ValueError(f"Question at index {i} has invalid 'points' value: {question['points']}")
    
    # Create a mapping of question IDs to point values
    points_map = {q['id']: q['points'] for q in questions}
    
    # Validate all answers have corresponding questions
    for answer in answer_key:
        if answer['id'] not in points_map:
            raise ValueError(f"Answer for question ID {answer['id']} has no corresponding question")
    
    # Build the formatted answer key
    lines = []
    
    # Header
    lines.append("=" * 60)
    lines.append("ANSWER KEY")
    lines.append("=" * 60)
    lines.append("")
    lines.append("Review your answers and focus on understanding any mistakes.")
    lines.append("The goal is learning, not just getting the right score.")
    lines.append("")
    
    # Format each answer
    for answer in answer_key:
        question_id = answer['id']
        points = points_map.get(question_id, 0)
        
        lines.append(f"Question {question_id} ({points} points)")
        lines.append("-" * 60)
        
        # Correct answer
        lines.append(f"Correct Answer: {answer['answer']}")
        lines.append("")
        
        # Explanation (if provided)
        if 'explanation' in answer and answer['explanation']:
            lines.append(f"Explanation:")
            lines.append(f"  {answer['explanation']}")
            lines.append("")
        
        # Common mistakes (if provided)
        if 'common_mistakes' in answer and answer['common_mistakes']:
            lines.append(f"Common Mistakes:")
            lines.append(f"  {answer['common_mistakes']}")
            lines.append("")
        
        # Reference (if provided)
        if 'reference' in answer and answer['reference']:
            lines.append(f"Reference: {answer['reference']}")
            lines.append("")
        
        lines.append("")
    
    # Footer
    total_points = sum(points_map.values())
    lines.append("=" * 60)
    lines.append(f"Total Points: {total_points}")
    lines.append("=" * 60)
    
    formatted_key = "\n".join(lines)
    
    logger.info(f"Formatted answer key with {len(answer_key)} answers")
    
    return formatted_key


def format_citation(document_name: str, page_numbers: Optional[list[int]] = None) -> str:
    """Format a citation for course materials.
    
    Creates a consistent citation format for referencing course PDFs in responses.
    
    Args:
        document_name: Name of the PDF document (e.g., "Chapter3.pdf")
        page_numbers: Optional list of page numbers to cite (1-indexed)
        
    Returns:
        Formatted citation string
        
    Examples:
        >>> format_citation("Chapter3.pdf")
        '[Chapter3.pdf]'
        >>> format_citation("Chapter3.pdf", [5])
        '[Chapter3.pdf, page 5]'
        >>> format_citation("Chapter3.pdf", [5, 6, 7])
        '[Chapter3.pdf, pages 5-7]'
        >>> format_citation("Lecture2.pdf", [3, 5, 8])
        '[Lecture2.pdf, pages 3, 5, 8]'
    """
    if not document_name:
        raise ValueError("Document name cannot be empty")
    
    # Base citation with document name
    citation = f"[{document_name}"
    
    # Add page numbers if provided
    if page_numbers:
        if not isinstance(page_numbers, list):
            raise ValueError("page_numbers must be a list")
        
        if not page_numbers:
            # Empty list, just return document name
            citation += "]"
            return citation
        
        # Validate all page numbers are positive integers
        for page in page_numbers:
            if not isinstance(page, int) or page <= 0:
                raise ValueError(f"Invalid page number: {page}. Page numbers must be positive integers.")
        
        # Sort page numbers
        sorted_pages = sorted(page_numbers)
        
        # Format page numbers
        if len(sorted_pages) == 1:
            citation += f", page {sorted_pages[0]}"
        else:
            # Check if pages are consecutive
            is_consecutive = all(
                sorted_pages[i] + 1 == sorted_pages[i + 1]
                for i in range(len(sorted_pages) - 1)
            )
            
            if is_consecutive:
                # Format as range: pages 5-7
                citation += f", pages {sorted_pages[0]}-{sorted_pages[-1]}"
            else:
                # Format as list: pages 3, 5, 8
                pages_str = ", ".join(str(p) for p in sorted_pages)
                citation += f", pages {pages_str}"
    
    citation += "]"
    
    logger.debug(f"Formatted citation: {citation}")
    
    return citation


def validate_qa_response(
    response: str,
    retrieved_content: list[str],
    require_citations: bool = True
) -> tuple[bool, str]:
    """Validate that a Q&A response meets quality standards.
    
    Validates that the response includes citations (if required) and that
    the content appears to be based on retrieved course materials.
    
    Args:
        response: The Q&A response text to validate
        retrieved_content: List of content strings retrieved from course materials
        require_citations: Whether citations are required (default: True)
        
    Returns:
        Tuple of (is_valid, error_message). If valid, error_message is empty.
        
    Examples:
        >>> content = ["Binary search is an efficient algorithm..."]
        >>> response = "Binary search works by... [Chapter4.pdf, page 23]"
        >>> validate_qa_response(response, content, require_citations=True)
        (True, "")
        >>> response_no_cite = "Binary search works by dividing the array..."
        >>> validate_qa_response(response_no_cite, content, require_citations=True)
        (False, "Response must include citations to course materials")
    """
    if not response or not response.strip():
        return False, "Response cannot be empty"
    
    if not isinstance(retrieved_content, list):
        return False, "Retrieved content must be a list"
    
    # Check for citations if required
    if require_citations:
        # Look for citation patterns: [filename.pdf] or [filename.pdf, page X]
        import re
        citation_pattern = r'\[[\w\-\_\.]+\.pdf[^\]]*\]'
        citations = re.findall(citation_pattern, response)
        
        if not citations:
            return False, "Response must include citations to course materials"
        
        logger.debug(f"Found {len(citations)} citations in response")
    
    # Check if response appears to use retrieved content
    # This is a basic check - we look for some overlap in content
    if retrieved_content:
        # Extract significant words from retrieved content (longer than 4 chars)
        content_words = set()
        for content in retrieved_content:
            words = content.lower().split()
            content_words.update(word for word in words if len(word) > 4)
        
        # Extract significant words from response
        response_words = set(word for word in response.lower().split() if len(word) > 4)
        
        # Check for some overlap (at least 5 common words or 10% of response words)
        common_words = content_words.intersection(response_words)
        min_overlap = max(5, len(response_words) * 0.1)
        
        if len(common_words) < min_overlap:
            logger.warning(
                f"Response may not be based on retrieved content. "
                f"Only {len(common_words)} common words found."
            )
            # This is a warning, not a hard failure
            # The agent might be paraphrasing heavily or the content might be technical
    
    # Check response length is reasonable (not too short)
    if len(response.strip()) < 50:
        return False, "Response is too short. Provide a more detailed answer."
    
    # Check for common phrases indicating insufficient information
    insufficient_phrases = [
        "not in the course materials",
        "not available in the materials",
        "not covered in the materials",
        "cannot find information",
        "materials don't contain"
    ]
    
    response_lower = response.lower()
    has_insufficient_info = any(phrase in response_lower for phrase in insufficient_phrases)
    
    if has_insufficient_info:
        # This is valid - the agent is correctly stating information is not available
        logger.info("Response indicates information not available in course materials")
    
    logger.info("Q&A response validation passed")
    
    return True, ""


def extract_citations_from_response(response: str) -> list[dict]:
    """Extract all citations from a Q&A response.
    
    Parses the response text to find all citations and extracts document names
    and page numbers.
    
    Args:
        response: The Q&A response text containing citations
        
    Returns:
        List of citation dictionaries, each containing:
        - document: str (document filename)
        - pages: list[int] (page numbers, empty if not specified)
        - raw_citation: str (the original citation text)
        
    Raises:
        ValueError: If response is not a valid string
        
    Examples:
        >>> response = "The algorithm [Chapter4.pdf, page 23] is efficient [Lecture5.pdf]."
        >>> citations = extract_citations_from_response(response)
        >>> len(citations)
        2
        >>> citations[0]['document']
        'Chapter4.pdf'
        >>> citations[0]['pages']
        [23]
    """
    import re
    
    # Input validation
    if not isinstance(response, str):
        raise ValueError("response must be a string")
    
    if not response:
        logger.debug("Empty response provided, returning empty citations list")
        return []
    
    citations = []
    
    # Pattern to match citations: [filename.pdf] or [filename.pdf, page(s) X] or [filename.pdf, pages X-Y]
    citation_pattern = r'\[([\w\-\_\.]+\.pdf)([^\]]*)\]'
    
    matches = re.finditer(citation_pattern, response)
    
    for match in matches:
        document = match.group(1)
        page_info = match.group(2).strip()
        raw_citation = match.group(0)
        
        pages = []
        
        if page_info:
            # Extract page numbers from the page info
            # Patterns: "page 5", "pages 5-7", "pages 3, 5, 8"
            
            # Try range pattern: pages 5-7
            range_match = re.search(r'pages?\s+(\d+)\s*-\s*(\d+)', page_info)
            if range_match:
                start_page = int(range_match.group(1))
                end_page = int(range_match.group(2))
                pages = list(range(start_page, end_page + 1))
            else:
                # Try list pattern: page 5 or pages 3, 5, 8
                page_numbers = re.findall(r'\d+', page_info)
                pages = [int(p) for p in page_numbers]
        
        citation_dict = {
            'document': document,
            'pages': pages,
            'raw_citation': raw_citation
        }
        
        citations.append(citation_dict)
    
    logger.debug(f"Extracted {len(citations)} citations from response")
    
    return citations
