# Flowly – AI-Powered Menstrual Cycle Tracking Application

## 1. Project Overview

Flowly is a privacy-focused menstrual health tracking application developed using Streamlit, TinyDB, SQLite, and local Large Language Models (LLMs) through Ollama.

The application enables users to:

* Track menstrual periods
* Record symptoms and moods
* Manage personal health information
* Visualize cycle history using an interactive calendar
* Predict future periods
* Receive AI-generated cycle insights
* Store all health data locally without cloud services

Flowly is designed to provide personalized wellness insights while maintaining complete user privacy.

---

# 2. Objectives

The primary objectives of Flowly are:

* Simplify menstrual cycle tracking
* Improve awareness of hormonal patterns
* Predict future menstrual periods
* Detect possible cycle irregularities
* Provide supportive wellness guidance
* Keep all sensitive health information on the user's device

---

# 3. Technology Stack

## Frontend

* Streamlit
* HTML/CSS Custom Styling
* Streamlit Calendar

## Backend

* Python

## Databases

### TinyDB

Used for:

* Period history
* User profile information

### SQLite

Used for:

* Additional health logs
* Medication records
* Sexual activity records
* Symptom tracking

## AI Engine

### Ollama

Runs locally on the user's computer.

### Gemma 3 (1B)

Used to generate:

* Cycle phase analysis
* Next period predictions
* Health observations
* Wellness messages

---

# 4. System Architecture

Flowly consists of four major components:

## Profile Management Module

Stores user-specific information:

* Birth year
* Weight
* Height
* Average cycle length
* Average period duration
* Contraceptive usage
* Medical conditions
* Symptoms
* Lifestyle habits

---

## Calendar Tracking Module

Allows users to:

* Select individual dates
* Select date ranges
* Log menstrual periods
* Record flow intensity
* Record moods

Each logged day is stored in TinyDB.

---

## Prediction Engine

Uses:

* Average cycle length
* Previous period records

To calculate:

* Predicted next period date
* Future cycle events

Predicted periods are displayed on the calendar using visual indicators.

---

## AI Insight Module

The application sends menstrual history and profile information to Gemma 3 through Ollama.

The AI returns:

```json
{
  "phase": "Follicular",
  "next_period": "2026-07-05",
  "health_check": "Cycle appears regular.",
  "vibe_message": "You're doing great!",
  "safety_disclaimer": "AI-generated insight."
}
```

The results are displayed in the dashboard.

---

# 5. Core Features

## Dashboard

Provides:

* Current cycle status
* AI-generated insights
* Health analysis
* Next period prediction
* Recent activity logs

---

## Profile Page

Users can maintain:

### Personal Information

* Birth year
* Weight
* Height

### Cycle Information

* Average cycle length
* Period duration
* Flow intensity
* Common symptoms

### Health Context

* Contraception methods
* Existing medical conditions

### Lifestyle Information

* Sleep duration
* Activity level
* Stress level

---

## Calendar Page

Interactive monthly calendar displaying:

### Logged Periods

Represented by:

🩸

### Predicted Future Periods

Represented by:

🔮

Supports:

* Single-day logging
* Multi-day period logging
* Mood tracking
* Flow intensity tracking

---

## History Management

Users can:

* View all period records
* Review mood logs
* Delete entries

---

# 6. Database Design

## TinyDB Tables

### periods

| Field | Type   |
| ----- | ------ |
| date  | String |
| flow  | String |
| moods | List   |

### user_info

| Field          | Type    |
| -------------- | ------- |
| birth_year     | Integer |
| weight         | Float   |
| height         | Float   |
| avg_cycle      | Integer |
| period_days    | Integer |
| contraceptive  | String  |
| conditions     | String  |
| flow_intensity | String  |
| symptoms       | String  |
| avg_sleep      | Float   |
| activity_level | String  |
| stress_level   | String  |

---

## SQLite Table

### other_logs

| Field      | Type    |
| ---------- | ------- |
| id         | Integer |
| date       | Text    |
| log_type   | Text    |
| details    | Text    |
| notes      | Text    |
| created_at | Text    |

---

# 7. AI Workflow

Step 1:
User records period information.

Step 2:
Flowly retrieves:

* User profile
* Historical cycle records

Step 3:
A structured prompt is generated.

Step 4:
Prompt is sent to Gemma 3 through Ollama.

Step 5:
Gemma analyzes the data.

Step 6:
Flowly displays:

* Current cycle phase
* Predicted next period
* Health observations
* Supportive guidance

---

# 8. Privacy and Security

Flowly follows a local-first architecture.

Key privacy features:

* No cloud storage
* No external APIs required
* Local AI inference
* Local database storage
* User-controlled health data

All information remains on the user's machine.

---

# 9. Limitations

Current limitations include:

* Predictions depend on user-entered data
* Limited medical interpretation
* No diagnosis capabilities
* Requires Ollama installation
* Requires a locally available Gemma model

---

# 10. Future Enhancements

Planned improvements include:

* Ovulation prediction
* Fertility window estimation
* Pregnancy mode
* Symptom trend analysis
* Cycle irregularity detection
* PCOS risk indicators
* PDF health reports
* Data export/import
* Mobile application version
* Multi-language support
* Enhanced AI health coaching

---

# 11. Conclusion

Flowly is a modern AI-assisted menstrual wellness platform that combines cycle tracking, health analytics, and local language model technology. By integrating Streamlit, TinyDB, SQLite, Ollama, and Gemma 3, the system provides personalized menstrual health insights while maintaining complete privacy and local data ownership.
