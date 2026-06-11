from tinydb import TinyDB, Query
import os
import sqlite3
from datetime import datetime

# ... rest of your db.py code (keep as is) ...
# Create a data folder if it doesn't exist
if not os.path.exists('data'):
    os.makedirs('data')

db = TinyDB('data/user_data.json')
periods_table = db.table('periods')
user_table = db.table('user_info')

def save_period_entry(date_str, flow, mood_list):
    """Saves a new period log to TinyDB."""
    periods_table.insert({
        'date': date_str,
        'flow': flow,
        'moods': mood_list
    })

def get_history():
    """Returns all logged periods sorted by date."""
    history = periods_table.all()
    # Sort by date string so the AI gets them in order
    return sorted(history, key=lambda x: x['date'])

def update_user_profile(birth_year, weight, height, avg_cycle, period_days,
                        contraceptive, conditions, flow_intensity, symptoms,
                        avg_sleep, activity_level, stress_level):
    user_table.truncate()
    user_table.insert({
        'birth_year':     birth_year,
        'weight':         weight,
        'height':         height,
        'avg_cycle':      avg_cycle,
        'period_days':    period_days,
        'contraceptive':  contraceptive,
        'conditions':     conditions,
        'flow_intensity': flow_intensity,
        'symptoms':       symptoms,
        'avg_sleep':      avg_sleep,
        'activity_level': activity_level,
        'stress_level':   stress_level,
    })


def delete_period_entry(date_str):
    """
    Removes a single day log from the database.
    Matches the 'date' string exactly (e.g., '2026-02-28').
    """
    Period = Query()
    # This removes any entry where the date matches the selected string
    periods_table.remove(Period.date == date_str)

def get_user_profile():
    """Retrieves user info or returns defaults."""
    data = user_table.all()
    return data[0] if data else {"age": 25, "weight": 60, "avg_cycle": 28}




def save_other_log(log_data):
    """
    Save non-period log entries (sexual activity, medication, symptoms)
    log_data: dict with keys: date, log_type, details, notes
    """
    import sqlite3
    from datetime import datetime
    
    conn = sqlite3.connect('lunaflow.db')
    c = conn.cursor()
    
    # Create table if not exists
    c.execute('''
        CREATE TABLE IF NOT EXISTS other_logs (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            date TEXT,
            log_type TEXT,
            details TEXT,
            notes TEXT,
            created_at TEXT,
            UNIQUE(date, log_type)
        )
    ''')
    
    # Convert details list to string if needed
    details_str = ', '.join(log_data.get('details', [])) if isinstance(log_data.get('details'), list) else log_data.get('details', '')
    
    try:
        c.execute('''
            INSERT OR REPLACE INTO other_logs 
            (date, log_type, details, notes, created_at)
            VALUES (?, ?, ?, ?, ?)
        ''', (
            log_data['date'],
            log_data['log_type'],
            details_str,
            log_data.get('notes', ''),
            datetime.now().isoformat()
        ))
        conn.commit()
        return True
    except Exception as e:
        print(f"Error saving log: {e}")
        return False
    finally:
        conn.close()





def get_other_logs():
    """Retrieve all non-period logs"""
    import sqlite3
    conn = sqlite3.connect('lunaflow.db')
    c = conn.cursor()
    
    c.execute('''
        SELECT date, log_type, details, notes, created_at 
        FROM other_logs 
        ORDER BY date DESC
    ''')
    
    rows = c.fetchall()
    conn.close()
    
    return [{'date': row[0], 'log_type': row[1], 'details': row[2], 'notes': row[3]} for row in rows]

def delete_other_log(date, log_type):
    """Delete a non-period log entry"""
    import sqlite3
    conn = sqlite3.connect('lunaflow.db')
    c = conn.cursor()
    c.execute('DELETE FROM other_logs WHERE date = ? AND log_type = ?', (date, log_type))
    conn.commit()
    conn.close()        