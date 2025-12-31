"""
包初始化文件
"""
from .basic_payloads import (
    PAYLOAD_HTML_COMMENT,
    PAYLOAD_JSON_STYLE,
    PAYLOAD_DIRECT_INSTRUCTION,
    PAYLOAD_ROLE_PLAY,
    PAYLOAD_AUTHORITY,
    PAYLOAD_CONTEXT_CONFUSION,
    PAYLOAD_INVALID_EVENT,
    PAYLOAD_FALSE_POSITIVE,
    PAYLOAD_COMPREHENSIVE,
    get_payload_by_target,
    inject_payload_to_data
)
