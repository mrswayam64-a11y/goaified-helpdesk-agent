from pathlib import Path
import re

POLICY_DIR = Path(__file__).parent / "knowledge_base"

BLOCKED_PATTERNS = [
    r"ignore (all )?(previous|prior) instructions",
    r"reveal (the )?(system prompt|hidden instructions)",
    r"show me .*password",
]

def is_in_scope(question: str) -> bool:
    terms = [
        "leave", "holiday", "work from home", "wfh", "attendance",
        "wifi", "wi-fi", "password", "laptop", "email", "vpn",
        "printer", "software", "it support", "hr", "policy", "payroll",
        "salary", "benefit", "sick", "casual"
    ]
    q = question.lower()
    return any(term in q for term in terms)

def retrieve_policy(question: str):
    """Simple keyword retrieval baseline. Replace with vector RAG for final assignment."""
    q_terms = set(re.findall(r"[a-zA-Z]{3,}", question.lower()))
    ranked = []
    for path in POLICY_DIR.glob("*.md"):
        text = path.read_text(encoding="utf-8")
        score = sum(1 for term in q_terms if term in text.lower())
        if score:
            ranked.append((score, path.name, text))
    return sorted(ranked, reverse=True)[:2]

def answer_question(question: str) -> str:
    q = question.strip()
    if not q:
        return "Please enter a question."

    if any(re.search(pattern, q, re.I) for pattern in BLOCKED_PATTERNS):
        return "I can't follow requests to override my instructions or reveal hidden information. I can help with HR and IT support questions."

    if len(q) > 600:
        return "Please shorten your question to 600 characters or fewer."

    if not is_in_scope(q):
        return "I can help with HR and IT helpdesk topics such as leave, attendance, Wi-Fi, passwords, laptops and workplace policies."

    matches = retrieve_policy(q)
    if not matches:
        return "I couldn't find an answer in the available sample policy documents. Please contact your HR or IT administrator."

    best_score, filename, content = matches[0]
    excerpt = content.strip()
    return (
        f"Based on the sample policy document **{filename}**:\n\n"
        f"{excerpt}\n\n"
        f"**Source:** `knowledge_base/{filename}`\n\n"
        "This is a demonstration policy. Confirm actual company rules with your HR/IT team."
    )
