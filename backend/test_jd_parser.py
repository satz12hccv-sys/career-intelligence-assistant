
from jobs.jd_parser import parse_job_description

jd_text = """
We are hiring an Angular Full Stack Developer.

Required skills:
Angular, React, Node.js, Python,
Django, AWS, MySQL and PostgreSQL.

Experience: 8 years.
"""

result = parse_job_description(jd_text)

print(result)
