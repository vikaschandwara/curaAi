"""
=========================================================
                    CuraAI Theme
=========================================================

This file contains the global Streamlit theme for CuraAI.

Keeping all custom styling here keeps app.py clean and
makes future UI updates significantly easier.

Responsibilities
----------------
• Global color palette
• Typography
• Sidebar styling
• Button styling
• Chat styling
• File uploader styling
• Responsive layout improvements

NOTE:
This file only injects CSS.
It DOES NOT contain any application logic.
"""

import streamlit as st


def load_theme():
    """
    Inject a custom CSS theme into the Streamlit application.

    This function should be called immediately after
    st.set_page_config() inside app.py.
    """

    st.markdown(
        """
<style>

/* ==========================================================
                        Google Font
========================================================== */

@import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&display=swap');


/* ==========================================================
                    Global Styling
========================================================== */

html,
body,
[class*="css"]{
    font-family: 'Inter', sans-serif;
}


/* Main Application */

.stApp{
    background-color:#0E1117;
}


/* ==========================================================
                        Sidebar
========================================================== */

section[data-testid="stSidebar"]{
    background:#161B22;
    border-right:1px solid #30363D;
}


/* Sidebar Headers */

section[data-testid="stSidebar"] h1,
section[data-testid="stSidebar"] h2,
section[data-testid="stSidebar"] h3{
    color:#F8FAFC;
}


/* ==========================================================
                        Main Headings
========================================================== */

h1{
    color:#F8FAFC;
    font-weight:700;
}

h2{
    color:#F8FAFC;
}

h3{
    color:#F8FAFC;
}

p{
    color:#CBD5E1;
}


/* ==========================================================
                        Buttons
========================================================== */

.stButton>button{

    width:100%;

    background:#4F8EF7;

    color:white;

    border:none;

    border-radius:12px;

    padding:0.65rem;

    font-weight:600;

    transition:0.25s ease;
}


.stButton>button:hover{

    background:#3B82F6;

    transform:translateY(-1px);

    box-shadow:0 6px 18px rgba(79,142,247,.30);
}


/* ==========================================================
                    Download Button
========================================================== */

.stDownloadButton>button{

    width:100%;

    border-radius:12px;

    font-weight:600;
}


/* ==========================================================
                    Chat Input
========================================================== */

[data-testid="stChatInput"]{

    border-radius:16px;

}


/* ==========================================================
                    File Uploader
========================================================== */

[data-testid="stFileUploader"]{

    border:2px dashed #4F8EF7;

    border-radius:16px;

    padding:12px;

    background:#161B22;

}


/* ==========================================================
                    Input Fields
========================================================== */

.stTextInput input{

    border-radius:12px;

}

textarea{

    border-radius:12px !important;

}


/* ==========================================================
                    Success Messages
========================================================== */

.stSuccess{

    border-radius:12px;

}


/* ==========================================================
                    Error Messages
========================================================== */

.stError{

    border-radius:12px;

}


/* ==========================================================
                    Warning Messages
========================================================== */

.stWarning{

    border-radius:12px;

}


/* ==========================================================
                    Info Messages
========================================================== */

.stInfo{

    border-radius:12px;

}


/* ==========================================================
                    Chat Messages
========================================================== */

/* User */

[data-testid="stChatMessage"]{

    border-radius:18px;

    padding:8px;

    margin-bottom:14px;

}


/* ==========================================================
                        Divider
========================================================== */

hr{

    border:0;

    height:1px;

    background:#30363D;

}


/* ==========================================================
                        Scrollbar
========================================================== */

::-webkit-scrollbar{

    width:8px;

}

::-webkit-scrollbar-thumb{

    background:#4F8EF7;

    border-radius:20px;

}

::-webkit-scrollbar-track{

    background:#161B22;

}


/* ==========================================================
                    Responsive Improvements
========================================================== */

@media (max-width:768px){

    .block-container{

        padding-left:1rem;

        padding-right:1rem;

    }

}


/* ==========================================================
                    Hide Streamlit Branding
========================================================== */

/* Footer */

footer{

    visibility:hidden;

}

/* Main Menu */

#MainMenu{

    visibility:hidden;

}

/* Deploy Button */

[data-testid="stDecoration"]{

    display:none;

}

</style>
        """,
        unsafe_allow_html=True
    )