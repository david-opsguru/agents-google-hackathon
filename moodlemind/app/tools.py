"""Agent tools for MoodleMind AI Agent.

This module provides tool functions that the Gemini agent can call to access
course materials, student data, and historical exam information.
"""

import logging
import os
import time
from datetime import datetime
from pathlib import Path
from typing import Optional, Callable, Any

from app.utils import DataStore, PDFReader


logger = logging.getLogger(__name__)


def retry_on_transient_error(
    func: Callable,
    max_retries: int = 3,
    initial_delay: float = 1.0,
    backoff_factor: float = 2.0
) -> Any:
    """Retry a function on transient errors with exponential backoff.
    
    Args:
        func: Function to execute
        max_retries: Maximum number of retry attempts
        initial_delay: Initial delay in seconds before first retry
        backoff_factor: Multiplier for delay between retries
        
    Returns:
        Result of the function call
        
    Raises:
        The last exception encountered if all retries fail
    """
    delay = initial_delay
    last_exception = None
    
    for attempt in range(max_retries):
        try:
            return func()
        except (IOError, OSError, ConnectionError, TimeoutError) as e:
            last_exception = e
            if attempt < max_retries - 1:
                logger.warning(
                    f"Transient error on attempt {attempt + 1}/{max_retries}: {e}. "
                    f"Retrying in {delay:.1f}s..."
                )
                time.sleep(delay)
                delay *= backoff_factor
            else:
                logger.error(
                    f"All {max_retries} retry attempts failed. Last error: {e}"
                )
        except Exception as e:
            # Non-transient errors should not be retried
            logger.error(f"Non-transient error encountered: {e}")
            raise
    
    # If we get here, all retries failed
    raise last_exception

# Initialize DataStore with data directory from environment or default
DATA_DIR = Path(os.getenv("MOODLEMIND_DATA_DIR", "./data"))
data_store = DataStore(data_dir=DATA_DIR)


def get_course_materials(course_id: str) -> dict:
    """Retrieves metadata about available course materials.
    
    This tool provides information about PDF files available for a course,
    including filenames, locations, and timestamps. Use this tool to discover
    what materials are available before reading specific content.
    
    Args:
        course_id: The unique identifier for the course
        
    Returns:
        Dictionary containing:
            - course_id: The course identifier
            - file_count: Number of PDF files available
            - files: List of file metadata dictionaries, each containing:
                - filename: Name of the PDF file
                - location: Full path to the file
                - size_bytes: File size in bytes
                - last_modified: ISO format timestamp of last modification
    
    Example:
        >>> get_course_materials("CS101")
        {
            "course_id": "CS101",
            "file_count": 5,
            "files": [
                {
                    "filename": "lecture1.pdf",
                    "location": "/data/courses/CS101/lecture1.pdf",
                    "size_bytes": 1024000,
                    "last_modified": "2024-01-15T10:30:00"
                },
                ...
            ]
        }
    """
    # Input validation
    if not course_id or not isinstance(course_id, str):
        error_msg = "course_id must be a non-empty string"
        logger.error(error_msg)
        return {
            "error": error_msg,
            "course_id": course_id,
            "file_count": 0,
            "files": []
        }
    
    if not course_id.strip():
        error_msg = "course_id cannot be empty or whitespace only"
        logger.error(error_msg)
        return {
            "error": error_msg,
            "course_id": course_id,
            "file_count": 0,
            "files": []
        }
    
    try:
        def fetch_materials():
            # Get list of PDF files from DataStore
            pdf_files = data_store.get_course_files(course_id)
            
            # Build metadata for each file
            files_metadata = []
            for pdf_path in pdf_files:
                try:
                    stat = pdf_path.stat()
                    files_metadata.append({
                        "filename": pdf_path.name,
                        "location": str(pdf_path.absolute()),
                        "size_bytes": stat.st_size,
                        "last_modified": datetime.fromtimestamp(stat.st_mtime).isoformat()
                    })
                except OSError as e:
                    logger.warning(f"Could not access file {pdf_path}: {e}")
                    # Continue with other files
                    continue
            
            return files_metadata
        
        # Use retry logic for transient errors
        files_metadata = retry_on_transient_error(fetch_materials)
        
        result = {
            "course_id": course_id,
            "file_count": len(files_metadata),
            "files": files_metadata
        }
        
        logger.info(f"Retrieved {len(files_metadata)} course materials for {course_id}")
        return result
        
    except FileNotFoundError as e:
        error_msg = f"Course materials not found for course '{course_id}': {str(e)}"
        logger.error(error_msg)
        return {
            "error": error_msg,
            "course_id": course_id,
            "file_count": 0,
            "files": []
        }
    except PermissionError as e:
        error_msg = f"Permission denied accessing course materials for '{course_id}': {str(e)}"
        logger.error(error_msg)
        return {
            "error": error_msg,
            "course_id": course_id,
            "file_count": 0,
            "files": []
        }
    except Exception as e:
        error_msg = f"Error retrieving course materials for '{course_id}': {str(e)}"
        logger.error(error_msg, exc_info=True)
        return {
            "error": error_msg,
            "course_id": course_id,
            "file_count": 0,
            "files": []
        }


def read_pdf_content(file_path: str, page_numbers: Optional[list[int]] = None) -> dict:
    """Reads and extracts text content from a PDF file.
    
    This tool extracts text from PDF files, either from all pages or from
    specific pages. Use this tool after discovering available materials with
    get_course_materials to read the actual content.
    
    Args:
        file_path: Path to the PDF file (can be absolute or relative)
        page_numbers: Optional list of specific page numbers to read (1-indexed).
                     If not provided, reads all pages.
        
    Returns:
        Dictionary containing:
            - file_path: The path to the PDF file
            - content: Extracted text content
            - page_count: Total number of pages in the PDF
            - pages_read: List of page numbers that were read
            - success: Boolean indicating if the operation succeeded
            - error: Error message if operation failed (only present on failure)
    
    Example:
        >>> read_pdf_content("/data/courses/CS101/lecture1.pdf", page_numbers=[1, 2])
        {
            "file_path": "/data/courses/CS101/lecture1.pdf",
            "content": "Lecture 1: Introduction to Computer Science...",
            "page_count": 25,
            "pages_read": [1, 2],
            "success": True
        }
    """
    # Input validation
    if not file_path or not isinstance(file_path, str):
        error_msg = "file_path must be a non-empty string"
        logger.error(error_msg)
        return {
            "file_path": str(file_path) if file_path else "",
            "content": "",
            "page_count": 0,
            "pages_read": [],
            "success": False,
            "error": error_msg
        }
    
    if not file_path.strip():
        error_msg = "file_path cannot be empty or whitespace only"
        logger.error(error_msg)
        return {
            "file_path": file_path,
            "content": "",
            "page_count": 0,
            "pages_read": [],
            "success": False,
            "error": error_msg
        }
    
    # Validate page_numbers if provided
    if page_numbers is not None:
        if not isinstance(page_numbers, list):
            error_msg = "page_numbers must be a list of integers"
            logger.error(error_msg)
            return {
                "file_path": file_path,
                "content": "",
                "page_count": 0,
                "pages_read": [],
                "success": False,
                "error": error_msg
            }
        
        if not page_numbers:
            error_msg = "page_numbers list cannot be empty (omit parameter to read all pages)"
            logger.error(error_msg)
            return {
                "file_path": file_path,
                "content": "",
                "page_count": 0,
                "pages_read": [],
                "success": False,
                "error": error_msg
            }
        
        for page in page_numbers:
            if not isinstance(page, int) or page <= 0:
                error_msg = f"Invalid page number: {page}. Page numbers must be positive integers."
                logger.error(error_msg)
                return {
                    "file_path": file_path,
                    "content": "",
                    "page_count": 0,
                    "pages_read": [],
                    "success": False,
                    "error": error_msg
                }
    
    try:
        pdf_path = Path(file_path)
        
        def read_pdf():
            # Get total page count
            page_count = PDFReader.get_page_count(pdf_path)
            
            # Extract text from specified pages or all pages
            if page_numbers:
                content = PDFReader.extract_text_from_pages(pdf_path, page_numbers)
                pages_read = page_numbers
            else:
                content = PDFReader.extract_text(pdf_path)
                pages_read = list(range(1, page_count + 1))
            
            return content, page_count, pages_read
        
        # Use retry logic for transient errors
        content, page_count, pages_read = retry_on_transient_error(read_pdf)
        
        result = {
            "file_path": str(pdf_path.absolute()),
            "content": content,
            "page_count": page_count,
            "pages_read": pages_read,
            "success": True
        }
        
        logger.info(
            f"Successfully read {len(pages_read)} pages from {pdf_path.name}"
        )
        return result
        
    except FileNotFoundError:
        error_msg = f"PDF file not found: {file_path}. Please verify the file path is correct."
        logger.error(error_msg)
        return {
            "file_path": file_path,
            "content": "",
            "page_count": 0,
            "pages_read": [],
            "success": False,
            "error": error_msg
        }
    except PermissionError:
        error_msg = f"Permission denied reading PDF file: {file_path}"
        logger.error(error_msg)
        return {
            "file_path": file_path,
            "content": "",
            "page_count": 0,
            "pages_read": [],
            "success": False,
            "error": error_msg
        }
    except ValueError as e:
        error_msg = f"Invalid file or page numbers: {str(e)}"
        logger.error(error_msg)
        return {
            "file_path": file_path,
            "content": "",
            "page_count": 0,
            "pages_read": [],
            "success": False,
            "error": error_msg
        }
    except Exception as e:
        error_msg = f"Error reading PDF file '{file_path}': {str(e)}"
        logger.error(error_msg, exc_info=True)
        return {
            "file_path": file_path,
            "content": "",
            "page_count": 0,
            "pages_read": [],
            "success": False,
            "error": error_msg
        }


def get_student_assignments(student_id: str, course_id: str) -> dict:
    """Retrieves student assignment data including grades and feedback.
    
    This tool provides detailed information about a student's assignments in a
    course, including grades, maximum points, topics, and lecturer feedback.
    Use this tool to analyze student performance and identify knowledge gaps.
    
    Args:
        student_id: The unique identifier for the student
        course_id: The unique identifier for the course
        
    Returns:
        Dictionary containing:
            - student_id: The student identifier
            - course_id: The course identifier
            - assignments: List of assignment dictionaries, each containing:
                - assignment_id: Unique identifier for the assignment
                - assignment_name: Name of the assignment
                - topic: Topic or concept covered
                - grade: Points earned by the student
                - max_grade: Maximum possible points
                - feedback: Lecturer's feedback or comments
                - date_submitted: Submission date
            - total_assignments: Number of assignments
            - success: Boolean indicating if the operation succeeded
            - error: Error message if operation failed (only present on failure)
    
    Example:
        >>> get_student_assignments("student123", "CS101")
        {
            "student_id": "student123",
            "course_id": "CS101",
            "assignments": [
                {
                    "assignment_id": "a1",
                    "assignment_name": "Homework 1",
                    "topic": "Variables and Data Types",
                    "grade": 8.0,
                    "max_grade": 10.0,
                    "feedback": "Good work, but missed edge cases",
                    "date_submitted": "2024-01-20"
                },
                ...
            ],
            "total_assignments": 5,
            "success": True
        }
    """
    # Input validation
    if not student_id or not isinstance(student_id, str):
        error_msg = "student_id must be a non-empty string"
        logger.error(error_msg)
        return {
            "student_id": student_id,
            "course_id": course_id,
            "assignments": [],
            "total_assignments": 0,
            "success": False,
            "error": error_msg
        }
    
    if not course_id or not isinstance(course_id, str):
        error_msg = "course_id must be a non-empty string"
        logger.error(error_msg)
        return {
            "student_id": student_id,
            "course_id": course_id,
            "assignments": [],
            "total_assignments": 0,
            "success": False,
            "error": error_msg
        }
    
    if not student_id.strip() or not course_id.strip():
        error_msg = "student_id and course_id cannot be empty or whitespace only"
        logger.error(error_msg)
        return {
            "student_id": student_id,
            "course_id": course_id,
            "assignments": [],
            "total_assignments": 0,
            "success": False,
            "error": error_msg
        }
    
    try:
        def fetch_assignments():
            # Get assignment data from DataStore
            assignment_data = data_store.get_assignment_data(student_id, course_id)
            return assignment_data
        
        # Use retry logic for transient errors
        assignment_data = retry_on_transient_error(fetch_assignments)
        
        # Validate assignment data structure
        if not isinstance(assignment_data, dict):
            raise ValueError("Assignment data must be a dictionary")
        
        assignments = assignment_data.get("assignments", [])
        
        # Validate each assignment has required fields
        required_fields = ["assignment_id", "assignment_name", "topic", "grade", "max_grade"]
        for i, assignment in enumerate(assignments):
            missing_fields = [field for field in required_fields if field not in assignment]
            if missing_fields:
                logger.warning(
                    f"Assignment at index {i} missing fields: {missing_fields}. "
                    f"This may affect knowledge gap analysis."
                )
        
        # Add metadata
        result = {
            "student_id": student_id,
            "course_id": course_id,
            "assignments": assignments,
            "total_assignments": len(assignments),
            "success": True
        }
        
        logger.info(
            f"Retrieved {result['total_assignments']} assignments for "
            f"student {student_id} in course {course_id}"
        )
        return result
        
    except FileNotFoundError:
        error_msg = (
            f"Assignment data not found for student '{student_id}' "
            f"in course '{course_id}'. Please verify the student ID and course ID are correct."
        )
        logger.error(error_msg)
        return {
            "student_id": student_id,
            "course_id": course_id,
            "assignments": [],
            "total_assignments": 0,
            "success": False,
            "error": error_msg
        }
    except PermissionError:
        error_msg = (
            f"Permission denied accessing assignment data for student '{student_id}' "
            f"in course '{course_id}'"
        )
        logger.error(error_msg)
        return {
            "student_id": student_id,
            "course_id": course_id,
            "assignments": [],
            "total_assignments": 0,
            "success": False,
            "error": error_msg
        }
    except ValueError as e:
        error_msg = f"Invalid assignment data format: {str(e)}"
        logger.error(error_msg)
        return {
            "student_id": student_id,
            "course_id": course_id,
            "assignments": [],
            "total_assignments": 0,
            "success": False,
            "error": error_msg
        }
    except Exception as e:
        error_msg = (
            f"Error retrieving assignments for student '{student_id}' "
            f"in course '{course_id}': {str(e)}"
        )
        logger.error(error_msg, exc_info=True)
        return {
            "student_id": student_id,
            "course_id": course_id,
            "assignments": [],
            "total_assignments": 0,
            "success": False,
            "error": error_msg
        }


def get_historical_exams(course_id: str, topic: Optional[str] = None) -> dict:
    """Retrieves historical exam questions for a course.
    
    This tool provides access to questions from previous exams, optionally
    filtered by topic. Use this tool to find relevant historical questions
    for practice test generation or to understand exam patterns.
    
    Args:
        course_id: The unique identifier for the course
        topic: Optional topic filter to retrieve only exams covering this topic
        
    Returns:
        Dictionary containing:
            - course_id: The course identifier
            - topic_filter: The topic filter applied (if any)
            - exams: List of exam dictionaries, each containing:
                - exam_id: Unique identifier for the exam
                - exam_date: Date when the exam was administered
                - questions: List of question dictionaries with:
                    - question_id: Unique identifier
                    - text: Question text
                    - question_type: Type (e.g., "multiple_choice")
                    - points: Points allocated
                    - topic: Topic covered
                    - difficulty: Difficulty level
                    - source: Always "historical" for these questions
                - topics_covered: List of topics in this exam
            - total_exams: Number of exams returned
            - total_questions: Total number of questions across all exams
            - success: Boolean indicating if the operation succeeded
            - error: Error message if operation failed (only present on failure)
    
    Example:
        >>> get_historical_exams("CS101", topic="Variables")
        {
            "course_id": "CS101",
            "topic_filter": "Variables",
            "exams": [
                {
                    "exam_id": "exam_2023_final",
                    "exam_date": "2023-12-15",
                    "questions": [...],
                    "topics_covered": ["Variables", "Data Types", "Loops"]
                }
            ],
            "total_exams": 1,
            "total_questions": 10,
            "success": True
        }
    """
    # Input validation
    if not course_id or not isinstance(course_id, str):
        error_msg = "course_id must be a non-empty string"
        logger.error(error_msg)
        return {
            "course_id": course_id,
            "topic_filter": topic,
            "exams": [],
            "total_exams": 0,
            "total_questions": 0,
            "success": False,
            "error": error_msg
        }
    
    if not course_id.strip():
        error_msg = "course_id cannot be empty or whitespace only"
        logger.error(error_msg)
        return {
            "course_id": course_id,
            "topic_filter": topic,
            "exams": [],
            "total_exams": 0,
            "total_questions": 0,
            "success": False,
            "error": error_msg
        }
    
    # Validate topic if provided
    if topic is not None:
        if not isinstance(topic, str):
            error_msg = "topic must be a string"
            logger.error(error_msg)
            return {
                "course_id": course_id,
                "topic_filter": topic,
                "exams": [],
                "total_exams": 0,
                "total_questions": 0,
                "success": False,
                "error": error_msg
            }
        
        if not topic.strip():
            error_msg = "topic cannot be empty or whitespace only (omit parameter for all topics)"
            logger.error(error_msg)
            return {
                "course_id": course_id,
                "topic_filter": topic,
                "exams": [],
                "total_exams": 0,
                "total_questions": 0,
                "success": False,
                "error": error_msg
            }
    
    try:
        def fetch_exams():
            # Get exam history from DataStore
            exam_data = data_store.get_exam_history(course_id, topic=topic)
            return exam_data
        
        # Use retry logic for transient errors
        exam_data = retry_on_transient_error(fetch_exams)
        
        # Validate exam data structure
        if not isinstance(exam_data, dict):
            raise ValueError("Exam history data must be a dictionary")
        
        exams = exam_data.get("exams", [])
        
        # Calculate total questions
        total_questions = sum(
            len(exam.get("questions", []))
            for exam in exams
        )
        
        result = {
            "course_id": course_id,
            "topic_filter": topic,
            "exams": exams,
            "total_exams": len(exams),
            "total_questions": total_questions,
            "success": True
        }
        
        logger.info(
            f"Retrieved {result['total_exams']} exams with "
            f"{total_questions} questions for course {course_id}"
            + (f" (filtered by topic: {topic})" if topic else "")
        )
        return result
        
    except FileNotFoundError:
        error_msg = (
            f"Exam history not found for course '{course_id}'. "
            f"Please verify the course ID is correct."
        )
        logger.error(error_msg)
        return {
            "course_id": course_id,
            "topic_filter": topic,
            "exams": [],
            "total_exams": 0,
            "total_questions": 0,
            "success": False,
            "error": error_msg
        }
    except PermissionError:
        error_msg = f"Permission denied accessing exam history for course '{course_id}'"
        logger.error(error_msg)
        return {
            "course_id": course_id,
            "topic_filter": topic,
            "exams": [],
            "total_exams": 0,
            "total_questions": 0,
            "success": False,
            "error": error_msg
        }
    except ValueError as e:
        error_msg = f"Invalid exam history format: {str(e)}"
        logger.error(error_msg)
        return {
            "course_id": course_id,
            "topic_filter": topic,
            "exams": [],
            "total_exams": 0,
            "total_questions": 0,
            "success": False,
            "error": error_msg
        }
    except Exception as e:
        error_msg = f"Error retrieving exam history for course '{course_id}': {str(e)}"
        logger.error(error_msg, exc_info=True)
        return {
            "course_id": course_id,
            "topic_filter": topic,
            "exams": [],
            "total_exams": 0,
            "total_questions": 0,
            "success": False,
            "error": error_msg
        }
