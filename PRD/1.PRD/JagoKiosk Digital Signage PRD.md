# **Project Brief (PRD Lite)**

## **Project Info**

| Field | Value |
| :---- | :---- |
| **Project Name** | JagoKiosk (Digital Signage CMS) |
| **Type** | MVP |
| **Team** | Darren |
| **Deadline** | TBD |
| **Tech Stack** | React \+ Node.js (Express) \+ Tauri |

## **1\. Problem & Solution**

### **Problem**

JagoAI has a low-end mini-PC (Intel NUC Celeron N3050, 8GB RAM) designated for the faculty lobby to act as an advertising medium (for JagoAI, JagoFarm, and partners). The hardware specifications are so low that running conventional web applications or standard heavy browsers (like Chrome) will cause severe lag or system crashes. Furthermore, the device does not have a keyboard or mouse attached for direct user interaction.

### **Solution**

JagoKiosk is a **local Digital Signage CMS** that automatically runs an image/video carousel in full-screen (kiosk mode) on the monitor. It includes a headless CMS feature allowing the admin to manage content (upload, delete, reorder posters) seamlessly using their personal smartphone connected to the same local WiFi network.

### **Target User**

Who      : JagoAI Admin & Partners (Content Managers)  
Problem  : Needs an easy way to update lobby screen ads without plugging in a physical keyboard/mouse.  
Device   : Smartphone (for Admin access), Kiosk Monitor (Player view).  
Tech     : Medium-High — Familiar with accessing local IP addresses in a mobile browser.

## **2\. Scope & Features**

### **In Scope (To Be Developed)**

| ID | Feature | Priority | Estimate |
| :---- | :---- | :---- | :---- |
| F-01 | **Kiosk Player (Frontend):** Auto-scrolling full-screen carousel, mouse cursor hidden. | Must Have | 1 day |
| F-02 | **Local API & Storage (Backend):** Node.js server to store and serve image/video files locally. | Must Have | 1 day |
| F-03 | **Admin Dashboard (Web):** Local web interface (/admin) to manage the playlist. | Must Have | 1.5 days |
| F-04 | **Upload & Reorder Content:** Admin can upload new files and drag-to-reorder the display sequence. | Must Have | 1 day |
| F-05 | **Tauri Wrapper:** Compile the React frontend and Node.js backend into a single JagoKiosk.exe. | Must Have | 1.5 days |

### **Out of Scope**

* Hand-gesture detection (canceled due to severe CPU limitations).  
* Cloud Database integration (all files and data are strictly stored in the NUC's local storage).  
* Complex user roles or authentication (a simple global PIN/Password is enough to protect the admin page).

## **3\. Success Criteria**

The project is considered successful if:

* \[ \] The JagoKiosk.exe file runs smoothly on the Intel Celeron N3050 without CPU usage constantly hitting 100%.  
* \[ \] The main display (Player) shows absolutely zero OS elements (no taskbar, no window borders, no mouse cursor).  
* \[ \] The Admin can open the dashboard via a smartphone by typing the NUC's local IP (e.g., 192.168.1.50:3000/admin).  
* \[ \] When the Admin uploads a new poster, the Player on the monitor automatically updates without requiring a manual app restart.

## **4\. User Flow**

\[Kiosk / Player Screen Flow\]  
OS Boot \--\> JagoKiosk.exe auto-starts   
          \--\> Runs Node API (Background sidecar)  
          \--\> Opens React App Full-screen (Frontend)  
          \--\> Fetches poster data from local API  
          \--\> Auto-scrolls in a continuous loop

\[Admin CMS / Smartphone Flow\]  
Connect to Faculty WiFi \--\> Open Mobile Browser \--\> Type \`http://\[LOCAL-IP-NUC\]:3000/admin\`  
  \+-- Enter Admin PIN  
  \+-- Enter Dashboard  
        \+-- Upload New Poster \--\> File saved to NUC \--\> Player auto-reloads the list  
        \+-- Delete Poster \--\> File deleted from local storage  
        \+-- Adjust duration (e.g., set to 10 seconds per slide)

## **5\. Tech Stack**

| Layer | Technology | Notes |
| :---- | :---- | :---- |
| **Frontend / Player** | React \+ Vite \+ Swiper.js | Extremely lightweight; provides smooth carousel animations. |
| **Backend / API** | Node.js (Express) \+ Multer | Handles form-data file uploads and API routing. |
| **Database** | SQLite (or local JSON file) | Very low overhead; won't burden the Celeron N3050. |
| **Auth** | Basic PIN / Static Token | Simple protection to prevent random students from accessing /admin. |
| **Compiler / Wrapper** | Tauri (Rust) | Converts the web app into a low-memory .exe binary. |

## **6\. Database Schema**

For simplicity, SQLite or a local JSON store (like LowDB) is sufficient.

\-- Table: posters  
CREATE TABLE posters (  
    id             INTEGER         PRIMARY KEY AUTOINCREMENT,  
    filename       VARCHAR(255)    NOT NULL,  \-- file name inside /uploads folder  
    display\_order  INTEGER         NOT NULL,  \-- sequence order for the carousel  
    duration\_sec   INTEGER         DEFAULT 10,-- time displayed on screen (seconds)  
    media\_type     VARCHAR(10)     DEFAULT 'image', \-- 'image' or 'video'  
    created\_at     TIMESTAMP       DEFAULT CURRENT\_TIMESTAMP  
);

**Note:** All uploaded images/videos will be saved directly into a local directory on the NUC (e.g., C:\\JagoKiosk\\uploads\\). The database only stores the filename and metadata.

## **7\. API Endpoints**

BASE URL: http://localhost:3000/api  (API Endpoint)  
          http://localhost:3000/admin (Admin Dashboard)

AUTH  
  POST  /auth/login       Verify Admin PIN, return simple token         | Public

PLAYLIST MANAGEMENT  
  GET   /posters          Fetch all poster data (ordered by display\_order)| Public (Player needs this)  
  POST  /posters          Upload new image/video file (multipart/form-data)| Auth required  
  PUT   /posters/reorder  Send a new array sequence to update positions | Auth required  
  DELETE /posters/:id     Delete a poster record and its physical file  | Auth required

## **8\. Project Structure**

jago-kiosk/  
├── src-tauri/              \# Rust backend / Kiosk window configuration  
│   ├── tauri.conf.json     \# Settings: fullscreen, borderless, hide cursor  
│   └── src/main.rs         \# Desktop application entry point  
│  
├── server/                 \# Node.js Express API (runs as a Tauri sidecar)  
│   ├── uploads/            \# Directory to store media sent from the smartphone  
│   ├── database.sqlite     \# Local SQLite DB file  
│   ├── routes/             \# API Endpoints (/posters, /auth)  
│   └── index.js            \# Node backend entry point  
│  
├── src/                    \# React Frontend  
│   ├── components/  
│   │   ├── KioskPlayer.jsx \# Auto-carousel screen (Swiper.js)  
│   │   └── Admin/          \# Admin dashboard components  
│   ├── App.jsx             \# Router (separating '/' and '/admin' views)  
│   └── main.jsx  
│  
└── package.json

## **9\. Timeline**

### **MVP Development**

| Week | Target | PIC |
| :---- | :---- | :---- |
| Week 1 | Init Tauri \+ React setup. Build UI Player & Carousel. | Darren |
| Week 2 | Setup Node.js backend, Multer file upload, build Admin UI. | Darren |
| Week 3 | Integrate Node.js backend to run automatically as a Tauri sidecar. | Darren |
| Week 4 | Kiosk Mode testing on N3050 hardware, Windows Auto-Start config. | Darren |

## **10\. Deliverables**

| Output | Format | Status |
| :---- | :---- | :---- |
| Source Code | GitHub Repository (Private JagoAI) | Todo |
| Executable App | JagoKiosk\_Setup.exe | Todo |
| Installation Guide | README.md (Details on setting up Windows Auto-Start) | Todo |

## **11\. Team & Roles**

| Name | Role | Responsibilities |
| :---- | :---- | :---- |
| Darren | Solo Developer / Full-stack | Responsible for UI design, React frontend, Node backend, Tauri configuration, and direct hardware QA testing on the Intel NUC. |

## **12\. Acceptance Criteria (Must Haves)**

### **F-01: Kiosk Player (Carousel)**

* \[ \] Opening route / displays full-screen media.  
* \[ \] Carousel automatically transitions to the next slide based on duration\_sec.  
* \[ \] If a new poster is uploaded via admin, the carousel updates its playlist automatically (e.g., via 5-second polling to GET /posters).

### **F-02 & F-03 & F-04: API & Admin Dashboard**

* \[ \] Admin can successfully upload JPG/PNG files via /admin on a mobile device.  
* \[ \] Admin can delete outdated posters.  
* \[ \] Newly uploaded posters immediately enter the main screen's carousel rotation.

### **F-05: Kiosk Deployment**

* \[ \] App successfully builds into a .exe file.  
* \[ \] Double-clicking the .exe launches it immediately into Full-screen mode with OS borders hidden.

## **13\. Risks & Mitigations**

| Risk | Solution / Fallback |
| :---- | :---- |
| Node.js sidecar fails to run inside Tauri wrapper. | Create a simple .bat (Batch) script that runs node server.js and JagoKiosk.exe simultaneously on Windows startup. |
| Intel N3050 freezes when transitioning huge resolution images. | Implement auto-resizing (max 1080p) on the Node.js backend using the sharp library before saving the uploaded file. |
| The display goes to sleep / OS Screensaver turns on. | Darren must manually configure Windows OS Settings on the NUC to disable "Sleep" and "Turn off display". |

## **14\. Open Questions**

| Question | Owner | Status |
| :---- | :---- | :---- |
| Can the NUC's local IP on the campus network be set to Static? (To prevent the Admin URL from changing daily). | Darren | Open |
| Do we need to support MP4 Video uploads (requires specific codecs in the frontend) or stick to Images (JPG/PNG) for v1? | Darren | Open |

