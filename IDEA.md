Temporary name for the product : MoodleMind ( or : LearnSync AI)
Product vision (Elevator Pitch): " Turn the Moodle from a passive file archive to a personal and proactive academic mentor, accompanying the student throughout the semester and maximizing their chances of success "

 Key features of the -AI Agent
Based on your ideas, here's how you can package them into defined capabilities :
1. " Gap Radar" " (Knowledge Gap Detection) the -Agent will analyze the assignments the student submitted (including grades and lecturer comments) and his previous tests. He will be able to say : " I noticed that in assignments 2 and 4, which dealt with 'tree data structure', you lost 30% of your points. This is a topic that appears in 80% of past exams. It's worth focusing on this." "
2. Smart Learning Program Engine (Smart Study Planner) The student enters the test date and how many hours a day they can study. -Agent will build a daily Gantt for him :
Day 1-2 : Going over mandatory materials + completing knowledge gaps (from the previous section) .
Day 3-4 : Solving specific questions from past exams -Agent Carrot .
Day 5 : Simulation .
3. Custom Practice Generator (Personalized Practice Generator) Instead of solving an entire test from the past, the -Agent will create a "Frankenstein test" (or completely new questions) that is tailored to the student's level and the topics in which he is weak, all based on the style of questions that the lecturer tends to ask (based on the test database in the model) .
4. Course-based chatbot (Course-Specific Assistant) Ability to ask questions about the material and receive answers only from the summaries, presentations, and lecture videos of the specific course. Prevents "hallucinations" "(Hallucinations) of language models, because it is limited to the content that the lecturer has approved .

 How will this work technically? (Points to the development team)
Since this is a Google hackathon, it is highly recommended to use Google's tools. Google Cloud. The classic architecture for this is RAG (Retrieval-Augmented Generation) :
Data pull (Data Ingestion): A script that pulls from -Moodle files PDF, Word and presentations ( with the help of Moodle API).
Data processing : Converting texts to vectors (Embeddings) and saving them in a vector database ( like Vertex AI Vector Search).
the -Agent: Using the Gemini family model ( available at -Vertex AI) that will receive the student's prompt, extract the relevant information from -His Moodle , and will generate the answer or learning plan .

 Why this idea wins hackathons ?
Feasibility (Feasibility): It's easy to develop a working prototype (MVP). You don't need to interface with the real university model at the hackathon; it's enough to set up a demo environment with 5 files. PDF of a real course and some "tests" and create the agent to work on them .
High impact : A huge target audience that uses the system daily and experiences frustration .
Personalization : A true combination of AI that creates value that didn't exist before (not just "smart search", but creating a personalized learning path) .

