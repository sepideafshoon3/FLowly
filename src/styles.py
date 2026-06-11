def get_custom_styles():
    return """
    <style>
    /* Main Background */
    .stApp {
        background: linear-gradient(180deg, #FFF5F7 0%, #FFFFFF 100%);
    }

    /* Sidebar Styling */
    [data-testid="stSidebar"] {
        background-color: #FFF0F3 !important;
        border-right: 1px solid #FFD1DC;
    }

    /* Trendy Buttons */
    .stButton>button {
        width: 100%;
        border-radius: 25px;
        border: none;
        background: linear-gradient(90deg, #FF85A2 0%, #FFB6C1 100%);
        color: white;
        font-weight: bold;
        padding: 10px;
        transition: 0.3s;
    }
    
    .stButton>button:hover {
        transform: scale(1.02);
        box-shadow: 0px 4px 15px rgba(255, 133, 162, 0.3);
    }

    /* Info Cards */
    div[data-testid="stMetricValue"] {
        color: #D63384;
    }
    </style>
    """