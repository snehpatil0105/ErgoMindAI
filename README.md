
# ErgoMind AI

![Python](https://img.shields.io/badge/Python-3.10-blue)
![PyQt6](https://img.shields.io/badge/GUI-PyQt6-green)
![OpenCV](https://img.shields.io/badge/Computer%20Vision-OpenCV-red)
![MediaPipe](https://img.shields.io/badge/AI-MediaPipe-orange)
![YOLOv8](https://img.shields.io/badge/Model-YOLOv8-purple)
![SQLite](https://img.shields.io/badge/Database-SQLite-blue)
![Platform](https://img.shields.io/badge/Platform-Windows-lightgrey)

**AI-Powered Ergonomic Health and Productivity Monitoring System**

ErgoMind AI is an intelligent desktop application that combines computer vision, artificial intelligence and behavioral analysis to monitor ergonomic conditions, screen usage and productivity in real time.

Using a standard webcam, the system analyzes posture, eye movements, fatigue indicators, screen distance and mobile phone presence. It also tracks application activity, provides intelligent recommendations and visualizes productivity through an interactive dashboard.

---

## Table of Contents

- [Problem Statement](#problem-statement)
- [Proposed Solution](#proposed-solution)
- [Key Features](#key-features)
- [Uniqueness and Innovation](#uniqueness-and-innovation)
- [Technology Stack](#technology-stack)
- [System Architecture](#system-architecture)
- [How It Works](#how-it-works)
- [Algorithms and AI Models](#algorithms-and-ai-models)
- [Project Structure](#project-structure)
- [Database Design](#database-design)
- [Installation and Setup](#installation-and-setup)
- [Usage](#usage)
- [Screenshots](#screenshots)
- [Security and Privacy](#security-and-privacy)
- [Testing](#testing)
- [Applications](#applications)
- [Limitations](#limitations)
- [Future Enhancements](#future-enhancements)
- [Troubleshooting](#troubleshooting)

---

## Problem Statement

Prolonged computer usage can contribute to poor posture, eye discomfort, fatigue, excessive screen exposure and reduced productivity.

Traditional screen-time trackers and break reminder applications primarily depend on fixed timers or application usage statistics. They generally lack the ability to analyze physical ergonomic conditions in real time.

ErgoMind AI addresses this gap by integrating webcam-based ergonomic monitoring and digital productivity analysis into a unified desktop application.

---

## Proposed Solution

ErgoMind AI uses pretrained computer vision models and rule-based algorithms to continuously analyze user behavior and provide actionable feedback.

The main objectives are to:

- Encourage healthier computer usage habits.
- Monitor posture, fatigue and screen distance.
- Identify potential mobile phone distractions.
- Analyze application usage and productivity patterns.
- Provide configurable alerts and break reminders.
- Present meaningful insights through an interactive dashboard.

The system operates using a standard webcam without requiring specialized wearable hardware.

---

## Key Features

| Feature | Description |
|---|---|
| Real-Time Webcam Monitoring | Displays processed camera frames, FPS and camera status. |
| Posture Detection | Identifies selected incorrect sitting and neck positions. |
| Eye Tracking | Analyzes facial landmarks and eye opening ratios. |
| Fatigue Analysis | Estimates fatigue using eye closure and heuristic scoring. |
| Screen Distance Monitoring | Identifies excessively close or distant viewing positions. |
| Head Position Detection | Analyzes horizontal and vertical head movements. |
| Mobile Detection | Detects visible mobile phones using YOLOv8n. |
| Productivity Monitoring | Tracks and classifies foreground application activity. |
| Screen Time Tracking | Records accumulated screen usage duration. |
| Analytics Dashboard | Visualizes productivity and screen usage information. |
| Intelligent Recommendations | Generates rule-based ergonomic suggestions. |
| Break Reminders | Provides configurable reminders during extended sessions. |
| Alert System | Supports popup notifications and audio alerts. |
| User Authentication | Provides registration, login and password recovery. |
| Email OTP Verification | Supports account verification through Gmail SMTP. |
| Customizable Settings | Allows users to configure thresholds and application categories. |
| Local Data Storage | Stores account information, analytics and preferences locally. |

Experimental modules also provide voice recommendations and context-awareness functionality. These are not fully integrated into the main monitoring workflow.

---

## Uniqueness and Innovation

ErgoMind AI combines ergonomic awareness and productivity monitoring rather than treating them as independent problems.

| Feature | Basic Break Reminder | Basic Productivity Tracker | ErgoMind AI |
|---|---|---|---|
| Break reminders | Yes | Varies | Yes |
| Application tracking | No | Yes | Yes |
| Productivity analysis | No | Yes | Yes |
| Posture detection | No | No | Yes |
| Fatigue analysis | No | No | Yes |
| Screen distance monitoring | No | No | Yes |
| Mobile phone detection | No | No | Yes |
| Integrated dashboard | Limited | Yes | Yes |

*This comparison represents typical software categories rather than independently evaluated commercial products.*

### Unique Selling Proposition

A unified AI-assisted desktop application that combines physical ergonomic monitoring, behavioral analysis and productivity insights using an ordinary webcam.

---

## Technology Stack

| Technology | Category | Purpose |
|---|---|---|
| Python 3.10 | Programming Language | Core application development |
| PyQt6 | GUI Framework | Desktop user interface |
| OpenCV | Computer Vision | Webcam capture and image processing |
| MediaPipe Face Mesh | AI Model | Facial landmarks and eye tracking |
| MediaPipe Pose | AI Model | Body landmarks and posture detection |
| YOLOv8n | Object Detection | Mobile phone detection |
| Ultralytics | AI Framework | YOLO model loading and inference |
| NumPy | Numerical Computing | Image and numerical operations |
| PyQtGraph | Visualization | Interactive analytics graphs |
| SQLite | Database | Local user account storage |
| JSON | Data Storage | Analytics and application preferences |
| bcrypt | Security | Password hashing and verification |
| python-dotenv | Configuration | Environment variable management |
| Gmail SMTP | Email Service | OTP delivery |
| pywin32 | Windows Integration | Foreground application tracking |
| plyer | Notifications | Desktop notifications |
| Qt Multimedia | Multimedia | Audio alerts |
| Edge TTS | Speech Generation | Experimental voice assistant |
| Threading | Concurrency | Background monitoring operations |
| Git and GitHub | Version Control | Source code management |

---

## System Architecture

ErgoMind AI follows a modular desktop architecture that separates computer vision, monitoring logic, authentication, data storage and graphical presentation.

```mermaid
flowchart TD
    A[Webcam] --> B[Central Hub]

    B --> C[MediaPipe Face Mesh]
    B --> D[MediaPipe Pose]
    B --> E[YOLOv8n]

    C --> F[Eye and Fatigue Analysis]
    C --> G[Distance Analysis]
    D --> H[Posture Analysis]
    E --> I[Mobile Detection]

    F --> J[Shared State]
    G --> J
    H --> J
    I --> J

    K[Application Activity Tracker] --> L[Productivity Analysis]
    L --> J

    J --> M[AI Decision Engine]
    M --> J
    J --> N[PyQt6 Dashboard]

    N --> O[Alerts and Recommendations]
    N --> P[Analytics and Settings]
    P --> Q[(JSON Storage)]

    R[Authentication System] --> S[(SQLite Database)]
    R --> T[Gmail SMTP]
    R --> N
```

### Major Components

- **Central Hub:** Coordinates camera processing and monitoring modules.
- **Shared State:** Transfers monitoring information between the background worker and graphical interface.
- **Computer Vision Modules:** Extract landmarks and detect objects.
- **Decision Engine:** Generates recommendations using predefined rules.
- **Productivity Manager:** Tracks and classifies application activity.
- **Authentication System:** Manages user accounts and OTP verification.
- **Dashboard:** Displays monitoring results, analytics and settings.

---

## How It Works

1. The application initializes the graphical interface, shared state and background monitoring worker.
2. Users register or log in through the authentication interface.
3. OpenCV captures real-time webcam frames.
4. MediaPipe extracts facial and body landmarks.
5. YOLOv8n detects visible mobile phones.
6. Monitoring modules calculate posture, fatigue, eye and distance indicators.
7. The productivity tracker retrieves foreground application information.
8. The decision engine evaluates monitoring conditions.
9. The dashboard displays updated metrics and recommendations.
10. Alerts are generated when configured conditions are satisfied.
11. Analytics and preferences are saved locally.

### Monitoring Workflow

```mermaid
flowchart TD
    A[Capture Camera Frame] --> B[Process Image]
    B --> C[Extract Landmarks and Detect Objects]
    C --> D[Calculate Monitoring Metrics]
    D --> E[Update Shared State]
    E --> F[Update Dashboard]
    F --> G{Alert Condition Met?}
    G -->|Yes| H[Generate Reminder]
    G -->|No| I[Continue Monitoring]
    H --> I
    I --> A
```

---

## Algorithms and AI Models

### 1. Eye Tracking

MediaPipe Face Mesh extracts facial landmarks around the eyes. Geometric distances between these landmarks are used to estimate eye opening.

The Eye Aspect Ratio is based on the relationship between vertical and horizontal eye distances.

The eye tracking module classifies eye conditions into blinking, tired eyes and open eyes using predefined thresholds.

### 2. Fatigue Detection

The fatigue analyzer combines eye opening, ergonomic scores and attention indicators.

The heuristic scoring mechanism classifies fatigue into:

- Low Fatigue
- Moderate Fatigue
- High Fatigue

These classifications are approximate indicators rather than medical assessments.

### 3. Posture Detection

MediaPipe Pose extracts body landmarks, including the nose, shoulders and ears.

Geometric relationships between these landmarks identify selected posture conditions such as:

- Good Posture
- Forward Neck
- Looking Down
- Looking Up
- Leaning Left or Right

### 4. Screen Distance Estimation

The relative viewing distance is estimated using the ratio between facial width and camera frame width.

```python
ratio = face_width / frame_width if frame_width else 0

if ratio > 0.32:
    status = "Too Close"
elif ratio > 0.18:
    status = "Optimal"
else:
    status = "Too Far"
```

This approach provides approximate relative distance rather than calibrated physical measurements.

### 5. Mobile Phone Detection

The pretrained YOLOv8n model identifies visible mobile phones in camera frames.

The detection module uses confidence filtering, bounding-box filtering and detection duration tracking to support distraction alerts.

### 6. Productivity Analysis

Foreground application titles are compared with customizable keyword categories:

- Productive
- Distracting
- Neutral

The productivity score considers productive activity duration and application switching frequency.

### 7. AI Decision Engine

The rule-based decision engine evaluates selected monitoring conditions and generates recommendations.

| Condition | Recommendation |
|---|---|
| High fatigue | Take a break |
| Incorrect posture | Correct posture |
| Screen too close | Adjust viewing distance |
| Normal conditions | Continue working |

The project uses pretrained AI models and custom heuristic logic. It does not train a separate neural network.

---

## Project Structure

```text
ErgoMindAI/
├── app/
│   ├── main_window.py
│   ├── analytics.py
│   ├── analytics_graphs.py
│   ├── analytics_storage.py
│   ├── productivity_storage.py
│   ├── settings.py
│   ├── profile_page.py
│   └── widgets/
│
├── auth/
│   ├── auth_manager.py
│   ├── email_sender.py
│   ├── login_window.py
│   ├── signup_window.py
│   ├── otp_manager.py
│   ├── otp_verification_window.py
│   ├── forgot_password_window.py
│   ├── password_setup_window.py
│   └── session_manager.py
│
├── core/
│   ├── central_hub.py
│   ├── shared_state.py
│   └── dashboard_renderer.py
│
├── database/
│   ├── database_manager.py
│   └── schema.py
│
├── modules/
│   ├── ai_decision_module/
│   ├── alert_system_module/
│   ├── context_awareness_module/
│   ├── distance_module/
│   ├── eye_tracking_module/
│   ├── face_detection_module/
│   ├── face_verification_module/
│   ├── fatigue_module/
│   ├── mobile_detection_module/
│   ├── posture_module/
│   ├── productivity_module/
│   ├── screen_distance_module/
│   ├── voice_assistant_module/
│   └── webcam_module/
│
├── assets/
│   ├── alert.wav
│   └── notification_beep.mp3
│
├── .env.example
├── .gitignore
├── main.py
├── requirements.txt
├── module.guide
└── README.md
```

The directory tree highlights the primary application files and modules.

---

## Database Design

SQLite is used for local user account management.

### Users Table

| Column | Data Type | Description |
|---|---|---|
| id | INTEGER | Primary key |
| username | TEXT | User display name |
| email | TEXT | Unique email address |
| password | TEXT | bcrypt password hash |
| verified | INTEGER | Verification status |
| created_at | TIMESTAMP | Account creation time in newer schema |

```mermaid
erDiagram
    USERS {
        INTEGER id PK
        TEXT username
        TEXT email UK
        TEXT password
        INTEGER verified
        TIMESTAMP created_at
    }
```

Analytics and productivity preferences are stored separately in local JSON files.

The database is automatically initialized when required. Older databases may not contain the `created_at` field.

---

## Installation and Setup

### Prerequisites

- Windows operating system
- Python 3.10
- Git
- Integrated or external webcam
- Internet connection for dependency installation and OTP delivery
- Gmail app password for email verification

### 1. Clone the Repository

```bash
git clone https://github.com/snehpatil0105/ErgoMindAI.git
cd ErgoMindAI
```

### 2. Create a Virtual Environment

```powershell
py -3.10 -m venv .venv
```

### 3. Activate the Virtual Environment

```powershell
.\.venv\Scripts\Activate.ps1
```

### 4. Install Dependencies

```powershell
python -m pip install -r requirements.txt
```

### 5. Configure Environment Variables

Create a `.env` file using the provided `.env.example` template.

```powershell
Copy-Item .env.example .env
```

Add your own Gmail credentials:

```env
MAIL_USERNAME=your_email@gmail.com
MAIL_PASSWORD=your_google_app_password
```

Google two-step verification and app password availability are required for SMTP authentication.

Never upload actual credentials to GitHub.

### 6. Configure the YOLO Model

Obtain the authorized pretrained `yolov8n.pt` model weights from Ultralytics and place them in the project root directory.

The model weights are excluded from version control.

### 7. Run the Application

```powershell
python main.py
```

The authentication interface will open. Register or log in to access the monitoring dashboard.

No separate backend server or database installation is required.

---

## Usage

1. Launch the application using `python main.py`.
2. Register an account or log in.
3. Access the main monitoring dashboard.
4. View live camera and ergonomic indicators.
5. Open Analytics to explore screen usage and productivity information.
6. Open Settings to customize alerts, break intervals and application categories.
7. Close the application when monitoring is no longer required.

### Default Alert Settings

| Alert | Default Duration |
|---|---|
| Screen Distance | 5 seconds |
| Fatigue | 60 seconds |
| Posture | 20 seconds |
| Mobile Detection | 15 seconds |
| Break Reminder | 30 minutes |

Supported settings can be customized through the application.

---

## Screenshots

### Authentication Interface

<!-- ![Login Interface](docs/screenshots/login.png) -->

### Main Dashboard

<!-- ![Main Dashboard](docs/screenshots/dashboard.png) -->

### Analytics Dashboard

<!-- ![Analytics Dashboard](docs/screenshots/analytics.png) -->

### Settings Interface

<!-- ![Settings Interface](docs/screenshots/settings.png) -->

Screenshots will be added to demonstrate the application interface.

---

## Security and Privacy

- Passwords are protected using bcrypt hashing.
- Database queries use parameterized statements.
- Email OTP verification supports account registration and recovery.
- Email credentials are stored in environment variables.
- Private databases and configuration files are excluded from Git.
- Camera frames are processed locally in the reviewed monitoring pipeline.

The following files are intentionally excluded from the repository:

```text
.env
.venv/
venv/
database/ergomind.db
analytics_data.json
productive_apps.json
yolov8n.pt
__pycache__/
```

The application accesses webcam frames and foreground-window information. Users should provide informed consent before monitoring.

Local data is not encrypted by the application, and account-specific analytics isolation requires further improvement.

---

## Testing

The project supports manual application testing and standalone module-level development tests.

| Test Area | Expected Functionality |
|---|---|
| Authentication | Registration and login |
| OTP Verification | Email delivery and verification |
| Password Recovery | Account password reset |
| Webcam | Live camera preview |
| Computer Vision | Monitoring status updates |
| Productivity | Application activity classification |
| Analytics | Visualization and data persistence |
| Settings | Configuration updates |
| Notifications | Popup and audio reminders |

The application has been successfully run locally following camera and dashboard corrections.

Formal model accuracy, inference latency and resource utilization benchmarks have not yet been established.

---

## Applications

ErgoMind AI can be used for:

- Student study sessions.
- Software development environments.
- Remote working environments.
- Personal productivity monitoring.
- Office ergonomic awareness.
- Computer vision demonstrations.
- Human-computer interaction research.
- Digital well-being applications.

---

## Limitations

- Currently designed for Windows.
- Monitoring depends on webcam quality and lighting.
- Fatigue and posture classifications use heuristic thresholds.
- Screen distance is an approximate estimate.
- Mobile detection identifies visible phones rather than confirmed usage.
- Application titles may not accurately represent productivity.
- Voice assistant and profile functionality require further integration.
- Formal accuracy and performance evaluation remains pending.

ErgoMind AI is intended for ergonomic awareness and productivity assistance, not medical diagnosis.

---

## Future Enhancements

- Personalized monitoring thresholds.
- Improved fatigue and posture classification.
- Calibrated screen distance estimation.
- Account-specific productivity analytics.
- Daily, weekly and monthly reports.
- Complete voice assistant integration.
- Consent-based camera activation.
- Improved data privacy controls.
- Performance optimization.
- Cross-platform compatibility.
- Standalone Windows executable and installer.
- Formal AI model evaluation.

These enhancements represent potential future development opportunities.

---

## Troubleshooting

| Issue | Possible Solution |
|---|---|
| Missing Python module | Install dependencies using requirements.txt |
| Camera not working | Check Windows camera permissions |
| Dashboard opens without camera | Run `python main.py` |
| YOLO model missing | Place yolov8n.pt in the project root |
| OTP not received | Verify Gmail SMTP configuration |
| SMTP authentication error | Verify the Gmail app password |
| MediaPipe compatibility error | Check Python and MediaPipe versions |
| Database connection error | Run the application from the project root |

Check dependency compatibility using:

```powershell
python -m pip check
```

Run without activating the virtual environment:

```powershell
.\.venv\Scripts\python.exe main.py
```

---

## Deployment

ErgoMind AI currently runs as a local Windows desktop application.

Future distribution may include packaging the application using PyInstaller. A production installer has not yet been established.

---

## Contributing

Suggestions, bug reports and technical improvements are welcome, subject to applicable licensing conditions.

Contributions should preserve the modular architecture, maintain code readability and avoid including private credentials or personal monitoring data.

---

## License

A project license has not yet been selected.

Third-party libraries, pretrained models and audio resources are subject to their respective licensing conditions.

---

## References

- [Python](https://docs.python.org/3/)
- [OpenCV](https://docs.opencv.org/)
- [MediaPipe](https://github.com/google-ai-edge/mediapipe)
- [Ultralytics YOLO](https://docs.ultralytics.com/)
- [PyQt6](https://www.riverbankcomputing.com/software/pyqt/)
- [PyQtGraph](https://pyqtgraph.readthedocs.io/)
- [SQLite](https://www.sqlite.org/docs.html)

---

**ErgoMind AI — Monitor Smarter. Work Better. Build Healthier Digital Habits.**
