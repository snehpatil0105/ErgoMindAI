MAIN_STYLE = """

/* =========================
   MAIN WINDOW
========================= */

QWidget{

    background-color:#07111F;

    font-family:Segoe UI;
}


/* =========================
   LEFT PANEL
========================= */

#leftPanel{

    background:qlineargradient(
        spread:pad,
        x1:0,
        y1:0,
        x2:1,
        y2:1,

        stop:0 #071633,
        stop:1 #0B3B8C
    );

    border-top-left-radius:20px;

    border-bottom-left-radius:20px;
}


/* =========================
   RIGHT PANEL
========================= */

#rightPanel{

    background:white;

    border-top-right-radius:20px;

    border-bottom-right-radius:20px;
}


/* =========================
   LOGO
========================= */

#logo{

    color:white;

    font-size:22px;

    font-weight:600;

    background:transparent;
}


/* =========================
   LEFT TITLE
========================= */

#leftTitle{

    color:white;

    font-size:58px;

    font-weight:700;

    line-height:74px;

    background:transparent;
}


/* =========================
   LEFT SUBTITLE
========================= */

#leftSubtitle{

    color:rgba(255,255,255,0.82);

    font-size:17px;

    line-height:28px;

    background:transparent;
}


/* =========================
   FOOTER
========================= */

#footer{

    color:rgba(255,255,255,0.70);

    font-size:13px;

    background:transparent;
}


/* =========================
   MAIN TITLE
========================= */

#mainTitle{

    color:#111827;

    font-size:38px;

    font-weight:700;

    background:transparent;
}


/* =========================
   SUB TITLE
========================= */

#subTitle{

    color:#64748B;

    font-size:15px;

    background:transparent;
}


/* =========================
   INPUT FIELDS
========================= */

QLineEdit{

    background:white;

    border:1px solid #D1D5DB;

    border-radius:14px;

    padding:16px;

    font-size:15px;

    color:#111827;
}


QLineEdit:focus{

    border:2px solid #2563EB;
}


/* =========================
   PRIMARY BUTTON
========================= */

#primaryButton{

    background:qlineargradient(
        spread:pad,
        x1:0,
        y1:0,
        x2:1,
        y2:0,

        stop:0 #1D4ED8,
        stop:1 #2563EB
    );

    border:none;

    border-radius:14px;

    color:white;

    font-size:16px;

    font-weight:600;
}


#primaryButton:hover{

    background:#1D4ED8;
}


/* =========================
   LINK BUTTON
========================= */

#linkButton{

    background:transparent;

    border:none;

    color:#2563EB;

    font-size:14px;

    font-weight:600;
}

"""