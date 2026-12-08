SETTINGS_PAGE_STYLE = """
QWidget{
    background:#F8FAFC;
    color:#0F172A;
    font-family:'Segoe UI';
}

QFrame#settingCard{
    background:white;
    border:1px solid #E2E8F0;
    border-radius:24px;
}

QLabel#title{
    font-size:18px;
    font-weight:700;
    color:#0F172A;
}

QLabel#desc{
    font-size:13px;
    color:#64748B;
}

QPushButton{
    background:white;
    border:1px solid #CBD5E1;
    border-radius:14px;
    padding:10px 18px;
    font-size:14px;
}

QPushButton:hover{
    border:1px solid #2563EB;
}

QComboBox{
    background:white;
    border:1px solid #CBD5E1;
    border-radius:12px;
    padding:10px;
    font-size:14px;
}

QCheckBox{
    font-size:14px;
}

QSlider::groove:horizontal{
    height:6px;
    background:#CBD5E1;
    border-radius:3px;
}

QSlider::handle:horizontal{
    background:#2563EB;
    width:16px;
    margin:-5px 0;
    border-radius:8px;
}
"""