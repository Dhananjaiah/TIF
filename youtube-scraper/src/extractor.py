"""
Regex-based entity extractor — company names, salary patterns, job roles.
Also computes final placement_confidence score.
"""

import logging
import re

log = logging.getLogger(__name__)

COMPANIES = [
    "TCS", "Tata Consultancy", "Infosys", "Wipro", "Cognizant", "Accenture",
    "IBM", "Capgemini", "HCL", "HCL Tech", "Deloitte", "Tech Mahindra",
    "Amazon", "AWS", "Google", "Microsoft", "Oracle", "SAP", "Salesforce",
    "Dell", "Dell Technologies", "HP", "Hewlett", "Cisco", "Intel",
    "Kyndryl", "DXC", "Unisys", "Mphasis", "Hexaware", "Mindtree",
    "L&T", "LTI", "Larsen", "Persistent", "NIIT", "Zensar", "Infotech",
]

SALARY_PATTERNS = [
    r"\b(\d+(?:\.\d+)?)\s*(?:to|-)\s*(\d+(?:\.\d+)?)\s*(?:lpa|lakh|l\b)",
    r"\b(\d+(?:\.\d+)?)\s*(?:lpa|lakh|l\s*per\s*annum)\b",
    r"\b(\d{2,3})\s*(?:%|percent|percentage)\s*hike\b",
    r"\b(\d+)x\s*(?:hike|salary|package)\b",
    r"salary\s*(?:of\s*)?(?:rs\.?\s*)?(\d+(?:,\d+)*(?:\.\d+)?)\s*(?:k|thousand|lakh|lpa)\b",
    r"package\s*(?:of\s*)?(?:rs\.?\s*)?(\d+(?:,\d+)*(?:\.\d+)?)\s*(?:k|thousand|lakh|lpa)\b",
    r"ctc\s*(?:of\s*)?(?:rs\.?\s*)?(\d+(?:\.\d+)?)\s*(?:lpa|lakh)\b",
]

ROLES = [
    "DevOps Engineer", "Cloud Engineer", "AWS Engineer", "Azure Engineer",
    "GCP Engineer", "SRE", "Site Reliability Engineer", "Platform Engineer",
    "Kubernetes Engineer", "K8s Engineer", "Terraform Engineer",
    "Ansible Engineer", "Linux Admin", "Linux Administrator",
    "System Administrator", "Cloud Architect", "Solutions Architect",
    "Data Engineer", "Data Analyst", "BI Engineer", "Middleware Admin",
    "Jenkins Engineer", "CI/CD Engineer", "Automation Engineer",
    "Infrastructure Engineer", "Network Engineer", "Security Engineer",
    "Full Stack Developer", "Backend Developer", "Software Engineer",
]


def _find_company(text: str) -> str:
    t_lower = text.lower()
    for company in COMPANIES:
        if company.lower() in t_lower:
            return company
    return ""


def _find_salary(text: str) -> str:
    t_lower = text.lower()
    for pattern in SALARY_PATTERNS:
        match = re.search(pattern, t_lower, re.IGNORECASE)
        if match:
            return match.group(0).strip()
    return ""


def _find_role(text: str) -> str:
    t_lower = text.lower()
    for role in ROLES:
        if role.lower() in t_lower:
            return role
    return ""


def _compute_confidence(
    comment: dict,
    company: str,
    salary: str,
    role: str,
) -> float:
    base = comment.get("_confidence_base", 0.0)
    score = base

    if company:
        score += 0.20
    if role:
        score += 0.10
    if salary:
        score += 0.10

    # Sentiment boost/penalty
    sentiment = comment.get("sentiment", "neutral")
    if sentiment == "positive":
        score += 0.05
    elif sentiment == "negative":
        score -= 0.15

    # Like count boost
    likes = comment.get("likes", 0)
    if likes >= 10:
        score += 0.05
    if likes >= 50:
        score += 0.05

    return round(min(max(score, 0.0), 1.0), 2)


class EntityExtractor:
    def extract(self, comment: dict) -> dict:
        text = comment.get("comment_text", "")
        company = _find_company(text)
        salary = _find_salary(text)
        role = _find_role(text)
        confidence = _compute_confidence(comment, company, salary, role)
        comment["mentioned_company"] = company
        comment["mentioned_salary"] = salary
        comment["mentioned_role"] = role
        comment["placement_confidence"] = confidence
        return comment

    def extract_all(self, comments: list) -> list:
        for c in comments:
            self.extract(c)
        with_company = sum(1 for c in comments if c.get("mentioned_company"))
        with_role = sum(1 for c in comments if c.get("mentioned_role"))
        with_salary = sum(1 for c in comments if c.get("mentioned_salary"))
        log.info(
            f"Entities — company: {with_company}, role: {with_role}, salary: {with_salary}"
        )
        return comments
