# Requirements Document

## Introduction

MoodleMind is an AI-powered academic mentor system that transforms Moodle from a passive file repository into a proactive learning assistant. The system uses a Retrieval-Augmented Generation (RAG) architecture built on Google Cloud's Vertex AI platform with Gemini LLM to provide personalized academic support throughout the semester. The system analyzes course materials, student performance data, and past exams to identify knowledge gaps, generate study plans, create personalized practice questions, and provide course-specific assistance.

## Glossary

- **MoodleMind**: The AI-powered academic mentor agent
- **RAG_System**: Retrieval-Augmented Generation system combining vector search with LLM
- **Data_Ingestion_Subsystem**: Component responsible for importing course materials and student data
- **Vector_Database**: Vertex AI Vector Search storage for document embeddings
- **Gap_Radar**: Feature that identifies student knowledge gaps
- **Study_Planner**: Feature that generates personalized study schedules
- **Practice_Generator**: Feature that creates personalized practice questions
- **Course_Assistant**: Chat interface for course-specific questions
- **Embedding**: Numerical vector representation of text content
- **Knowledge_Gap**: Topic or concept where student demonstrates underperformance

## Requirements

### Requirement 1: Data Ingestion from Course Materials

**User Story:** As a student, I want the system to access my course materials, so that the AI mentor can provide assistance based on actual course content.

#### Acceptance Criteria

1. THE Data_Ingestion_Subsystem SHALL provide a mechanism to retrieve course materials from a Moodle instance
2. WHEN a document file is provided (PDF, DOCX, PPTX, or image), THE Data_Ingestion_Subsystem SHALL use AI-based parsing to extract and ingest its content
3. THE Data_Ingestion_Subsystem SHALL use Gemini's multimodal capabilities to parse documents of any supported format
4. WHERE the system operates in MVP mode, THE Data_Ingestion_Subsystem SHALL simulate Moodle API access by reading files from a local directory

### Requirement 2: Student Performance Data Ingestion

**User Story:** As a student, I want the system to analyze my academic performance, so that it can identify areas where I need improvement.

#### Acceptance Criteria

1. THE Data_Ingestion_Subsystem SHALL ingest student-submitted assignments
2. THE Data_Ingestion_Subsystem SHALL ingest student grades
3. THE Data_Ingestion_Subsystem SHALL ingest lecturer feedback on student work
4. WHEN student performance data is ingested, THE Data_Ingestion_Subsystem SHALL associate the data with the specific student identifier

### Requirement 3: Past Exam Database Ingestion

**User Story:** As a student, I want the system to analyze past exams, so that I can understand what topics are frequently tested and how questions are structured.

#### Acceptance Criteria

1. THE Data_Ingestion_Subsystem SHALL ingest past exam documents
2. WHEN past exams are ingested, THE Data_Ingestion_Subsystem SHALL extract question patterns
3. WHEN past exams are ingested, THE Data_Ingestion_Subsystem SHALL identify topic frequency across exams

### Requirement 4: Document Processing and Embedding Generation

**User Story:** As a system administrator, I want course materials converted into searchable embeddings, so that the AI can quickly retrieve relevant information.

#### Acceptance Criteria

1. WHEN a document is ingested, THE RAG_System SHALL extract textual content from the document
2. WHEN textual content is extracted, THE RAG_System SHALL clean the text by removing formatting artifacts
3. WHEN text is cleaned, THE RAG_System SHALL convert the text into numerical vector embeddings
4. THE RAG_System SHALL use Vertex AI embedding models to generate embeddings
5. WHEN embeddings are generated, THE RAG_System SHALL store them in the Vector_Database with associated metadata
6. THE Vector_Database SHALL store metadata including source document name, course identifier, and topic tags

### Requirement 5: Knowledge Gap Detection (Gap Radar)

**User Story:** As a student, I want to identify my knowledge gaps, so that I can focus my study efforts on areas where I'm weakest.

#### Acceptance Criteria

1. WHEN student performance data is available, THE Gap_Radar SHALL analyze assignments, grades, and feedback to identify underperforming topics
2. WHEN knowledge gaps are identified, THE Gap_Radar SHALL cross-reference weak topics with their frequency in past exams
3. WHEN knowledge gaps are identified, THE Gap_Radar SHALL cross-reference weak topics with their importance in past exams
4. THE Gap_Radar SHALL generate a summary report listing identified knowledge gaps
5. THE Gap_Radar SHALL rank knowledge gaps by priority based on exam frequency and current performance
6. THE Gap_Radar SHALL recommend specific areas of focus for the student

### Requirement 6: Personalized Study Plan Generation

**User Story:** As a student, I want a structured study plan tailored to my schedule and knowledge gaps, so that I can prepare effectively for exams.

#### Acceptance Criteria

1. THE Study_Planner SHALL accept a test date as input
2. THE Study_Planner SHALL accept daily available study hours as input
3. WHEN test date and study hours are provided, THE Study_Planner SHALL calculate the total available study time
4. WHEN generating a study plan, THE Study_Planner SHALL incorporate knowledge gaps identified by Gap_Radar
5. THE Study_Planner SHALL generate a day-by-day structured study schedule
6. THE Study_Planner SHALL allocate time for reviewing mandatory course materials
7. THE Study_Planner SHALL allocate time for targeted practice on weak areas
8. THE Study_Planner SHALL allocate time for full-length exam simulations
9. THE Study_Planner SHALL distribute study activities across available days to avoid overload

### Requirement 7: Personalized Practice Question Generation

**User Story:** As a student, I want practice questions tailored to my weak areas, so that I can improve my understanding of difficult topics.

#### Acceptance Criteria

1. WHEN knowledge gaps are identified, THE Practice_Generator SHALL generate new practice questions targeting those specific gaps
2. WHEN generating questions, THE Practice_Generator SHALL analyze the style of questions from past exams
3. WHEN generating questions, THE Practice_Generator SHALL analyze the format of questions from past exams
4. WHEN generating questions, THE Practice_Generator SHALL analyze the difficulty level of questions from past exams
5. THE Practice_Generator SHALL generate questions that mimic the lecturer's question style
6. THE Practice_Generator SHALL assemble custom practice tests by combining relevant questions from different past exams
7. WHEN assembling practice tests, THE Practice_Generator SHALL prioritize questions covering the student's knowledge gaps

### Requirement 8: Course-Specific Question Answering

**User Story:** As a student, I want to ask questions about course materials and receive accurate answers, so that I can clarify concepts without waiting for office hours.

#### Acceptance Criteria

1. THE Course_Assistant SHALL provide a chat interface for student questions
2. WHEN a student asks a question, THE Course_Assistant SHALL retrieve relevant context from the Vector_Database
3. WHEN generating a response, THE Course_Assistant SHALL use only information from ingested course materials
4. THE Course_Assistant SHALL limit responses to content from the specific course being queried
5. IF a question cannot be answered using available course materials, THEN THE Course_Assistant SHALL inform the student that the information is not available in the course materials
6. WHEN generating responses, THE Course_Assistant SHALL cite the source document from which information was retrieved

### Requirement 9: RAG-Based Response Generation

**User Story:** As a system architect, I want the AI to ground its responses in actual course materials, so that students receive accurate, course-specific information without hallucinations.

#### Acceptance Criteria

1. WHEN MoodleMind generates any response, THE RAG_System SHALL first retrieve relevant context from the Vector_Database
2. THE RAG_System SHALL use Vertex AI Vector Search to perform similarity searches
3. WHEN context is retrieved, THE RAG_System SHALL pass the context to the Gemini LLM along with the user query
4. THE RAG_System SHALL configure the Gemini LLM to generate responses based strictly on the provided context
5. WHEN no relevant context is found, THE RAG_System SHALL instruct the LLM to indicate insufficient information

### Requirement 10: Personalization Engine

**User Story:** As a student, I want all AI outputs to be personalized to my specific situation, so that I receive relevant and actionable guidance.

#### Acceptance Criteria

1. WHEN generating gap analysis, THE MoodleMind SHALL use the individual student's performance data
2. WHEN generating study plans, THE MoodleMind SHALL use the individual student's knowledge gaps and schedule
3. WHEN generating practice questions, THE MoodleMind SHALL target the individual student's weak areas
4. THE MoodleMind SHALL maintain separate profiles for each student
5. THE MoodleMind SHALL not mix data between different students

### Requirement 11: MVP Demo Environment

**User Story:** As a developer, I want a demo environment with sample data, so that I can demonstrate system capabilities without requiring a live Moodle integration.

#### Acceptance Criteria

1. THE Data_Ingestion_Subsystem SHALL support operation with a local directory of static files
2. THE demo environment SHALL contain a minimum of 5 representative course documents in PDF format
3. THE demo environment SHALL contain sample student data including 2 to 3 graded assignments with feedback
4. THE demo environment SHALL contain a database of 2 to 3 sample past exams
5. WHEN operating in demo mode, THE MoodleMind SHALL function identically to production mode except for data source

### Requirement 12: AI-Based Document Parsing and Text Extraction

**User Story:** As a system administrator, I want reliable text extraction from various document formats using AI, so that all course content is available for AI processing.

#### Acceptance Criteria

1. WHEN parsing any document, THE Data_Ingestion_Subsystem SHALL use Gemini's multimodal API to extract text content
2. THE Data_Ingestion_Subsystem SHALL support PDF, DOCX, PPTX, and image formats through a unified AI-based parser
3. WHEN parsing documents, THE AI parser SHALL extract all text content including headers, footers, tables, and slide content
4. IF a document contains unreadable or corrupted content, THEN THE Data_Ingestion_Subsystem SHALL log an error and extract whatever content is accessible
5. WHEN text extraction is complete, THE Data_Ingestion_Subsystem SHALL validate that content was extracted and return structured results

### Requirement 13: Vector Search and Retrieval

**User Story:** As a system architect, I want efficient similarity search across course materials, so that the AI can quickly find relevant information for student queries.

#### Acceptance Criteria

1. WHEN a query is submitted, THE Vector_Database SHALL convert the query text into an embedding vector
2. WHEN a query embedding is generated, THE Vector_Database SHALL perform similarity search against stored document embeddings
3. THE Vector_Database SHALL return the top K most similar document chunks based on cosine similarity
4. WHEN returning results, THE Vector_Database SHALL include both the text content and associated metadata
5. THE Vector_Database SHALL complete similarity searches within 2 seconds for typical queries
