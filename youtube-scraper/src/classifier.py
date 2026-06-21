"""
Keyword-based testimonial classifier.
Categories: A=Placement, B=Salary Hike, C=Interview Success, D=Positive Feedback
"""

import logging
import re

log = logging.getLogger(__name__)

CATEGORY_A_KEYWORDS = [
    r"got placed", r"got a job", r"got job", r"selected", r"hired",
    r"offer letter", r"joined company", r"joined\s+\w+", r"switched company",
    r"after completing this course", r"because of your course",
    r"got my first job", r"got first job", r"got my job", r"landed a job",
    r"placed in", r"placed at", r"join ayyanu", r"join chesanu",
    r"job దొరికింది", r"job vaccindate", r"selected ayyanu",
]

CATEGORY_B_KEYWORDS = [
    r"\d+\s*(?:lpa|lakh|l\s*per\s*annum)\s*to\s*\d+",
    r"salary\s+(?:hike|increased|doubled|tripled|3x|2x|raised)",
    r"\d+\s*(?:%|percent)\s*hike",
    r"salary\s+hike", r"package\s+increased", r"ctc\s+increased",
    r"switched.*salary", r"salary.*switch", r"3x hike", r"2x hike",
    r"salary\s+\d+x", r"increment", r"appraisal", r"pay\s+raise",
    r"salary\s+\d+\s*(?:lpa|lakh)", r"hike ayyindi", r"salary increase",
]

CATEGORY_C_KEYWORDS = [
    r"cleared\s+(?:the\s+)?interview", r"cracked\s+(?:the\s+)?interview",
    r"cleared\s+(?:the\s+)?\w+\s+interview", r"passed\s+interview",
    r"interview\s+(?:clear|crack|pass)", r"got\s+(?:the\s+)?interview",
    r"interview\s+(?:questions?|scenarios?)\s+(?:asked|helped|matched)",
    r"interview\s+lo\s+(?:help|use|asked)", r"interview\s+crack",
    r"l1\s+cleared", r"l2\s+cleared", r"technical\s+round\s+cleared",
    r"cleared\s+technical", r"cleared\s+all\s+rounds",
]

CATEGORY_D_KEYWORDS = [
    r"best\s+(?:trainer|teacher|course|content|channel|sir)",
    r"excellent\s+(?:explanation|content|course|teaching)",
    r"thank\s+you\s+(?:sir|jai|so\s+much)",
    r"thanks\s+(?:sir|jai|a\s+lot|so\s+much)",
    r"great\s+(?:course|explanation|content|teaching|video)",
    r"amazing\s+(?:course|content|explanation|video)",
    r"learned\s+a\s+lot", r"very\s+helpful", r"highly\s+recommend",
    r"awesome\s+(?:course|content|sir)", r"superb\s+(?:explanation|content)",
    r"very\s+good\s+(?:explanation|content|course)",
    r"chala\s+(?:helpful|easy|clear|good)", r"clear\s+ga\s+(?:explain|chepparu)",
    r"easy\s+ga\s+(?:explain|understand)", r"super\s+(?:sir|explanation|content)",
]

POSITIVE_PLACEMENT_KEYWORDS = [
    "got placed", "got a job", "selected", "hired", "offer letter",
    "joined", "switched", "placement", "job", "offer", "role",
    "devops engineer", "cloud engineer", "aws engineer", "sre",
    "platform engineer", "kubernetes engineer", "terraform engineer",
    "linux admin", "system admin",
]


def _match_any(text: str, patterns: list) -> bool:
    t = text.lower()
    return any(re.search(p, t) for p in patterns)


def _count_placement_keywords(text: str) -> int:
    t = text.lower()
    return sum(1 for kw in POSITIVE_PLACEMENT_KEYWORDS if kw in t)


class TestimonialClassifier:
    def classify(self, text: str) -> tuple:
        """Returns (category, is_testimonial, confidence_base)."""
        if not text or not text.strip():
            return "D", False, 0.0

        if _match_any(text, CATEGORY_A_KEYWORDS):
            kw_count = _count_placement_keywords(text)
            confidence_base = min(0.5 + kw_count * 0.08, 0.85)
            return "A", True, confidence_base

        if _match_any(text, CATEGORY_B_KEYWORDS):
            return "B", True, 0.75

        if _match_any(text, CATEGORY_C_KEYWORDS):
            return "C", True, 0.70

        if _match_any(text, CATEGORY_D_KEYWORDS):
            return "D", True, 0.45

        return "D", False, 0.0

    def classify_all(self, comments: list) -> list:
        for c in comments:
            cat, is_testimonial, conf_base = self.classify(c.get("comment_text", ""))
            c["category"] = cat
            c["is_testimonial"] = is_testimonial
            c["_confidence_base"] = conf_base
        testimonial_count = sum(1 for c in comments if c["is_testimonial"])
        log.info(f"Classified {len(comments)} comments — {testimonial_count} testimonials found")
        return comments
