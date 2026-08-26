project = "A-SPICE Requirements"
copyright = "2026"

extensions = ["myst_parser", "sphinx_needs"]
source_suffix = {".md": "markdown"}
exclude_patterns = ["_build", "Thumbs.db", ".DS_Store"]

html_theme = "furo"
html_title = "A-SPICE Requirements"

myst_enable_extensions = ["colon_fence"]

needs_id_required = True
needs_id_regex = r"^[A-Z][A-Z0-9_]{4,}$"
needs_build_json = True

needs_types = [
    {"directive": "stakeholder_req", "title": "Stakeholder Requirement", "prefix": "STKH_", "color": "#BFD8D2", "style": "node"},
    {"directive": "system_req", "title": "System Requirement", "prefix": "SYS_", "color": "#FEDCD2", "style": "node"},
    {"directive": "software_req", "title": "Software Requirement", "prefix": "SWE_", "color": "#DF744A", "style": "node"},
    {"directive": "hardware_req", "title": "Hardware Requirement", "prefix": "HWE_", "color": "#DCB239", "style": "node"},
    {"directive": "system_arch", "title": "System Architecture", "prefix": "SYSARCH_", "color": "#A8D0E6", "style": "node"},
    {"directive": "software_arch", "title": "Software Architecture", "prefix": "SWEARCH_", "color": "#84CEEB", "style": "node"},
    {"directive": "hardware_arch", "title": "Hardware Architecture", "prefix": "HWEARCH_", "color": "#C1C8E4", "style": "node"},
    {"directive": "verification", "title": "Verification Criterion", "prefix": "VER_", "color": "#90CCF4", "style": "node"},
    {"directive": "test_case", "title": "Test Case", "prefix": "TEST_", "color": "#55BCC9", "style": "node"},
]

needs_fields = {
    "status": {
        "schema": {"enum": ["draft", "review", "approved", "ready", "rejected"]}
    },
    "aspice_process": {"schema": {"type": "string"}},
    "owner": {"schema": {"type": "string", "minLength": 1}},
    "asil": {"schema": {"type": "string", "enum": ["QM", "A", "B", "C", "D"]}},
    "verification_method": {
        "schema": {
            "type": "string",
            "enum": ["Analysis", "Inspection", "Review", "Test"],
        }
    },
}

needs_links = {
    "links": {"incoming": "links incoming", "outgoing": "links"},
    "derives": {"incoming": "is derived by", "outgoing": "derives from"},
    "satisfies": {"incoming": "is satisfied by", "outgoing": "satisfies"},
    "implements": {"incoming": "is implemented by", "outgoing": "implements"},
    "verifies": {"incoming": "is verified by", "outgoing": "verifies"},
}

needs_schema_definitions_from_json = "schemas.json"
