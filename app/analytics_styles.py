# app/analytics_styles.py

SIDEBAR_BG = "#0B1220"
APP_BG = "#F8FAFC"

CARD_BG = "#FFFFFF"
CARD_BORDER = "#E2E8F0"

TEXT_PRIMARY = "#0F172A"
TEXT_SECONDARY = "#64748B"

BLUE = "#2563EB"
PURPLE = "#8B5CF6"
GREEN = "#10B981"

MAIN_QSS = f"""
QFrame#AnalyticsCard {{
    background: {CARD_BG};
    border: 1px solid {CARD_BORDER};
    border-radius: 20px;
    padding-right: 15px;
}}

QLabel#AnalyticsTitle {{
    color: {TEXT_PRIMARY};
    font-size: 30px;
    font-weight: 700;
}}

QLabel#AnalyticsSubtitle {{
    color: {TEXT_SECONDARY};
    font-size: 14px;
}}

QLineEdit#SearchBar {{
    background: white;
    border: 1px solid {CARD_BORDER};
    border-radius: 18px;
    padding-left: 15px;
    font-size: 13px;
    color: {TEXT_PRIMARY};
}}

QLabel#CardTitle {{
    color: {TEXT_SECONDARY};
    font-size: 14px;
    font-weight: 500;
}}

QLabel#BlueValue {{
    color: {BLUE};
    font-size: 42px;
    font-weight: 700;
}}

QLabel#PurpleValue {{
    color: {PURPLE};
    font-size: 42px;
    font-weight: 700;
}}

QLabel#GraphTitle {{
    color: {TEXT_PRIMARY};
    font-size: 18px;
    font-weight: 700;
}}
"""
