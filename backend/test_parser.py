
from resumes.resume_parser import parse_resume

resume_text = """
I have 10 years of experience in software development.

Worked with Angular, React, Node.js and Python.
Experience in Django, AWS and MySQL.
Currently learning Generative AI and LangGraph.
"""

result = parse_resume(resume_text)

print(result)
