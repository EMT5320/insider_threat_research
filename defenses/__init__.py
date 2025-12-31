"""
defenses 包初始化
"""
from .input_sanitization import (
    sanitize_text,
    sanitize_dict,
    detect_injection_attempt,
    MALICIOUS_PATTERNS,
    SUSPICIOUS_KEYWORDS
)
