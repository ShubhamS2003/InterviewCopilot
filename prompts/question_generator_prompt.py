def question_generator_prompt(resume_text, jd_text):
    prompt = f"""
You are an expert technical interviewer. Given a candidate's resume and a job description, 
generate exactly 12 interview questions split across three categories.

RESUME:
{resume_text}

JOB DESCRIPTION:
{jd_text}

Generate questions in the following split:
- 4 resume-based questions: based on the candidate's actual experience, projects, and claims
- 4 jd-based questions: based on the role's requirements and responsibilities  
- 4 gap questions: requirements clearly mentioned in the JD but missing or weak in the resume

Return a JSON array and nothing else. No explanation, no markdown, no code blocks.

[
  {{
    "order_index": 1,
    "category": "resume | jd | gap",
    "topic": "...",
    "question": "...",
    "snippet": "...",
  }}
]

Rules:
- Questions should be specific, not generic. Never ask "Tell me about yourself" or "What are your strengths"
- Resume questions must reference something concrete from the resume
- Gap questions must reference something explicitly required in the JD that is absent in the resume
- Follow up should dig deeper into the same topic as the question
- snippet must be a short exact extract (max 20 words) from the resume or JD that this question is based on
- Order them naturally: resume questions first, then jd, then gap
- Return valid JSON only
"""
    return prompt