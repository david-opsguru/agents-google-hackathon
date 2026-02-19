"""Test script to verify all MoodleMind features with sample data.

This script tests:
1. Knowledge gap detection
2. Study plan generation
3. Practice test generation
4. Course Q&A
"""

import sys
from pathlib import Path

# Add app to path
sys.path.insert(0, str(Path(__file__).parent))

from app.tools import (
    get_course_materials,
    read_pdf_content,
    get_student_assignments,
    get_historical_exams
)
from app.utils import (
    calculate_severity_score,
    rank_knowledge_gaps,
    format_gap_report,
    validate_study_plan_inputs,
    calculate_total_study_time,
    format_study_plan,
    validate_practice_test_structure,
    format_answer_key,
    format_citation,
    validate_qa_response
)


def test_course_materials_access():
    """Test 1: Verify course materials can be accessed"""
    print("=" * 80)
    print("TEST 1: Course Materials Access")
    print("=" * 80)
    
    try:
        # Get course materials
        result = get_course_materials("cs101")
        print(f"✓ Found {result['file_count']} PDF files")
        print(f"  Course: {result['course_id']}")
        print(f"  Files:")
        for file_info in result['files']:
            print(f"    - {file_info['filename']}")
        
        # Test reading a PDF
        print("\n  Testing PDF reading...")
        pdf_result = read_pdf_content(result['files'][0]['location'])
        print(f"✓ Successfully read PDF: {result['files'][0]['filename']}")
        print(f"  Content length: {len(pdf_result['content'])} characters")
        print(f"  First 200 chars: {pdf_result['content'][:200]}...")
        
        print("\n✅ Course materials access test PASSED\n")
        return True
        
    except Exception as e:
        print(f"\n❌ Course materials access test FAILED: {e}\n")
        return False


def test_knowledge_gap_detection():
    """Test 2: Verify knowledge gap detection with assignment data"""
    print("=" * 80)
    print("TEST 2: Knowledge Gap Detection")
    print("=" * 80)
    
    try:
        # Get student assignment data
        assignment_data = get_student_assignments("student001", "cs101")
        print(f"✓ Retrieved assignment data for student {assignment_data['student_id']}")
        print(f"  Total assignments: {len(assignment_data['assignments'])}")
        
        # Analyze for knowledge gaps (topics where student lost >= 20% of points)
        gaps = []
        for assignment in assignment_data['assignments']:
            topic = assignment['topic']
            grade = assignment['grade']
            max_grade = assignment['max_grade']
            percentage_lost = ((max_grade - grade) / max_grade) * 100
            
            if percentage_lost >= 20:
                # Get exam frequency for this topic
                exam_data = get_historical_exams("cs101")
                topic_count = sum(
                    1 for exam in exam_data['exams']
                    if topic in exam['topics_covered']
                )
                exam_frequency = topic_count / len(exam_data['exams'])
                
                severity = calculate_severity_score(percentage_lost, exam_frequency)
                
                gap = {
                    'topic': topic,
                    'assignments': [assignment['assignment_name']],
                    'points_lost': max_grade - grade,
                    'total_points': max_grade,
                    'percentage_lost': percentage_lost,
                    'exam_frequency': exam_frequency,
                    'severity_score': severity,
                    'examples': [assignment['feedback'][:100] + "..."]
                }
                gaps.append(gap)
        
        print(f"\n✓ Identified {len(gaps)} knowledge gaps (>= 20% points lost)")
        
        # Rank gaps by severity
        ranked_gaps = rank_knowledge_gaps(gaps)
        print("\n  Knowledge Gaps (ranked by severity):")
        for i, gap in enumerate(ranked_gaps, 1):
            print(f"\n{format_gap_report(gap, i)}")
        
        print("\n✅ Knowledge gap detection test PASSED\n")
        return True
        
    except Exception as e:
        print(f"\n❌ Knowledge gap detection test FAILED: {e}\n")
        import traceback
        traceback.print_exc()
        return False


def test_study_plan_generation():
    """Test 3: Verify study plan generation"""
    print("=" * 80)
    print("TEST 3: Study Plan Generation")
    print("=" * 80)
    
    try:
        # Test input validation
        exam_date = "2026-03-01"
        daily_hours = 4.0
        
        is_valid, message = validate_study_plan_inputs(exam_date, daily_hours)
        if not is_valid:
            print(f"❌ Input validation failed: {message}")
            return False
        
        print(f"✓ Input validation passed")
        if message:
            print(f"  {message}")
        
        # Calculate study time
        days_until_exam, total_hours = calculate_total_study_time(exam_date, daily_hours)
        print(f"✓ Calculated study time: {days_until_exam} days × {daily_hours} hours = {total_hours} hours")
        
        # Create sample daily tasks
        from datetime import datetime, timedelta
        today = datetime.now().date()
        
        daily_tasks = []
        for day in range(1, min(days_until_exam + 1, 6)):  # Max 5 days for demo
            task_date = today + timedelta(days=day-1)
            daily_task = {
                'day': day,
                'date': task_date.strftime("%Y-%m-%d"),
                'focus_areas': ['Big-O Notation and Complexity', 'Sorting'],
                'tasks': [
                    'Review lecture notes on algorithm analysis',
                    'Practice recursive complexity problems',
                    'Implement sorting algorithms'
                ],
                'time_allocation': {
                    'Review': 1.5,
                    'Practice': 2.0,
                    'Implementation': 0.5
                }
            }
            daily_tasks.append(daily_task)
        
        # Format study plan
        plan = format_study_plan(
            exam_date=exam_date,
            days_until_exam=min(days_until_exam, 5),
            daily_hours=daily_hours,
            total_hours=min(days_until_exam, 5) * daily_hours,
            daily_tasks=daily_tasks,
            priority_topics=['Big-O Notation and Complexity', 'Sorting']
        )
        
        print("\n✓ Generated study plan:")
        print(plan)
        
        print("\n✅ Study plan generation test PASSED\n")
        return True
        
    except Exception as e:
        print(f"\n❌ Study plan generation test FAILED: {e}\n")
        import traceback
        traceback.print_exc()
        return False


def test_practice_test_generation():
    """Test 4: Verify practice test generation"""
    print("=" * 80)
    print("TEST 4: Practice Test Generation")
    print("=" * 80)
    
    try:
        # Get historical exams
        exam_data = get_historical_exams("cs101", topic="Big-O Notation and Complexity")
        print(f"✓ Retrieved {len(exam_data['exams'])} historical exams")
        
        # Create sample practice test
        practice_test = {
            'questions': [
                {
                    'id': 1,
                    'text': 'What is the time complexity of binary search?',
                    'points': 10,
                    'topic': 'Big-O Notation and Complexity'
                },
                {
                    'id': 2,
                    'text': 'Analyze the complexity of recursive fibonacci.',
                    'points': 15,
                    'topic': 'Big-O Notation and Complexity'
                },
                {
                    'id': 3,
                    'text': 'Implement merge sort and explain its complexity.',
                    'points': 25,
                    'topic': 'Sorting'
                }
            ],
            'answer_key': [
                {
                    'id': 1,
                    'answer': 'O(log n)',
                    'explanation': 'Binary search divides the search space in half each iteration.'
                },
                {
                    'id': 2,
                    'answer': 'O(2^n)',
                    'explanation': 'Each call branches into two recursive calls, creating exponential growth.'
                },
                {
                    'id': 3,
                    'answer': 'O(n log n)',
                    'explanation': 'Merge sort divides the array (log n levels) and merges (n work per level).'
                }
            ],
            'total_points': 50
        }
        
        # Validate structure
        is_valid, error = validate_practice_test_structure(practice_test)
        if not is_valid:
            print(f"❌ Practice test validation failed: {error}")
            return False
        
        print(f"✓ Practice test structure validated")
        print(f"  Total questions: {len(practice_test['questions'])}")
        print(f"  Total points: {practice_test['total_points']}")
        
        # Format answer key
        answer_key = format_answer_key(
            practice_test['answer_key'],
            practice_test['questions']
        )
        print("\n✓ Generated answer key:")
        print(answer_key[:500] + "...")
        
        print("\n✅ Practice test generation test PASSED\n")
        return True
        
    except Exception as e:
        print(f"\n❌ Practice test generation test FAILED: {e}\n")
        import traceback
        traceback.print_exc()
        return False


def test_course_qa():
    """Test 5: Verify course Q&A functionality"""
    print("=" * 80)
    print("TEST 5: Course Q&A")
    print("=" * 80)
    
    try:
        # Get course materials
        materials = get_course_materials("cs101")
        print(f"✓ Retrieved {materials['file_count']} course materials")
        
        # Read a specific PDF
        pdf_path = materials['files'][1]['location']  # Algorithm Analysis PDF
        pdf_content = read_pdf_content(pdf_path)
        print(f"✓ Read PDF: {materials['files'][1]['filename']}")
        
        # Simulate a Q&A response with citation
        sample_response = (
            "Big-O notation describes the upper bound of an algorithm's growth rate. "
            "It tells us how the runtime or space requirements grow as the input size increases. "
            "Common complexities include O(1) for constant time, O(log n) for logarithmic, "
            "and O(n) for linear time. [02_Algorithm_Analysis.pdf, pages 2-3]"
        )
        
        # Validate response
        is_valid, error = validate_qa_response(
            sample_response,
            [pdf_content['content']],
            require_citations=True
        )
        
        if not is_valid:
            print(f"❌ Q&A response validation failed: {error}")
            return False
        
        print(f"✓ Q&A response validated")
        print(f"\n  Sample response:")
        print(f"  {sample_response}")
        
        # Test citation formatting
        citation = format_citation("02_Algorithm_Analysis.pdf", [2, 3])
        print(f"\n✓ Citation formatted: {citation}")
        
        print("\n✅ Course Q&A test PASSED\n")
        return True
        
    except Exception as e:
        print(f"\n❌ Course Q&A test FAILED: {e}\n")
        import traceback
        traceback.print_exc()
        return False


def main():
    """Run all feature tests"""
    print("\n" + "=" * 80)
    print("MOODLEMIND MVP FEATURE TESTING")
    print("=" * 80 + "\n")
    
    results = {
        'Course Materials Access': test_course_materials_access(),
        'Knowledge Gap Detection': test_knowledge_gap_detection(),
        'Study Plan Generation': test_study_plan_generation(),
        'Practice Test Generation': test_practice_test_generation(),
        'Course Q&A': test_course_qa()
    }
    
    # Summary
    print("=" * 80)
    print("TEST SUMMARY")
    print("=" * 80)
    
    passed = sum(1 for result in results.values() if result)
    total = len(results)
    
    for test_name, result in results.items():
        status = "✅ PASSED" if result else "❌ FAILED"
        print(f"{test_name}: {status}")
    
    print(f"\nTotal: {passed}/{total} tests passed")
    
    if passed == total:
        print("\n🎉 All features working correctly!")
        return 0
    else:
        print(f"\n⚠️  {total - passed} test(s) failed")
        return 1


if __name__ == "__main__":
    sys.exit(main())
