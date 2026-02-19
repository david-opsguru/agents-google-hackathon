# MoodleMind Sample Data

This directory contains sample data for the MoodleMind AI Agent MVP demo.

## Structure

```
data/
├── courses/
│   └── cs101/
│       ├── 01_Data_Structures_Intro.pdf
│       ├── 02_Algorithm_Analysis.pdf
│       ├── 03_Sorting_Algorithms.pdf
│       ├── 04_Trees_BST.pdf
│       └── 05_Graph_Algorithms.pdf
├── assignments/
│   └── cs101/
│       └── student001.json
└── exams/
    └── cs101.json
```

## Course: CS101 - Introduction to Data Structures and Algorithms

### Course Materials (5 PDFs)

1. **01_Data_Structures_Intro.pdf** - Introduction to data structures including arrays, linked lists, stacks
2. **02_Algorithm_Analysis.pdf** - Big-O notation, time/space complexity analysis
3. **03_Sorting_Algorithms.pdf** - Bubble sort, merge sort, quick sort
4. **04_Trees_BST.pdf** - Binary trees, binary search trees, tree traversals
5. **05_Graph_Algorithms.pdf** - Graph representations, BFS, DFS, Dijkstra's algorithm

### Student Data

**Student ID:** student001  
**Student Name:** Alex Johnson

**Assignments (4 total):**

1. **Assignment 1: Arrays and Linked Lists** - 85/100
   - Good understanding of arrays
   - Issues with linked list implementation (off-by-one error)
   - Incorrect time complexity analysis

2. **Assignment 2: Algorithm Analysis** - 72/100 ⚠️ **Knowledge Gap**
   - Struggled with nested loops analysis
   - Incorrect recursive fibonacci complexity (wrote O(n) instead of O(2^n))
   - 28% points lost

3. **Assignment 3: Sorting Algorithms** - 78/100 ⚠️ **Knowledge Gap**
   - Merge sort has memory management issues
   - Quick sort partition logic fails with duplicates
   - Incorrect algorithm selection recommendations
   - 22% points lost

4. **Assignment 4: Trees and BST** - 88/100
   - Strong performance overall
   - Minor issue with BST delete operation (two-children case)

### Historical Exams

**4 exams available:**

1. **Midterm 2025 Fall** - 100 points, 6 questions
   - Topics: Data Structures, Big-O, Sorting, BST

2. **Final 2025 Fall** - 150 points, 7 questions
   - Topics: Data Structures, Big-O, Sorting, BST, Graphs

3. **Midterm 2024 Fall** - 100 points, 5 questions
   - Topics: Data Structures, Big-O, Sorting

4. **Quiz 2026 Spring** - 50 points, 4 questions
   - Topics: Big-O, Sorting

## Testing the Data

Run the feature test script to verify all data is accessible:

```bash
uv run python test_features.py
```

This will test:
- ✅ Course materials access (reading PDFs)
- ✅ Knowledge gap detection (analyzing assignment data)
- ✅ Study plan generation (creating personalized schedules)
- ✅ Practice test generation (using historical exams)
- ✅ Course Q&A (answering questions with citations)

## Using with the Agent

Start the playground to interact with the agent:

```bash
make playground
```

Then try queries like:
- "What are my knowledge gaps in CS101?"
- "Create a study plan for my exam on March 15th. I can study 3 hours per day."
- "Generate a practice test focusing on my weak areas."
- "What is the time complexity of merge sort?"

## Data Format

### Assignment Data Format (JSON)
```json
{
  "student_id": "student001",
  "course_id": "cs101",
  "assignments": [
    {
      "assignment_id": "a1",
      "assignment_name": "Assignment 1",
      "topic": "Topic Name",
      "grade": 85.0,
      "max_grade": 100.0,
      "feedback": "Detailed feedback...",
      "date_submitted": "2026-01-15"
    }
  ]
}
```

### Exam History Format (JSON)
```json
{
  "course_id": "cs101",
  "exams": [
    {
      "exam_id": "midterm_2025_fall",
      "exam_date": "2025-10-15",
      "exam_type": "midterm",
      "total_points": 100,
      "topics_covered": ["Topic1", "Topic2"],
      "questions": [
        {
          "question_id": "q1",
          "text": "Question text...",
          "question_type": "coding",
          "points": 20,
          "topic": "Topic1",
          "difficulty": "medium"
        }
      ]
    }
  ]
}
```

## Adding More Data

To add data for additional courses or students:

1. **Add course PDFs:** Place PDFs in `data/courses/{course_id}/`
2. **Add student data:** Create `data/assignments/{course_id}/{student_id}.json`
3. **Add exam history:** Create `data/exams/{course_id}.json`

The DataStore utility will automatically discover and load the new data.
