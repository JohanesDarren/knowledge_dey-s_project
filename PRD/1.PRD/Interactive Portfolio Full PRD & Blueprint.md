# **PRODUCT REQUIREMENTS DOCUMENT & SCENE BLUEPRINT**

## **DOCUMENT INFO**

* **Project Name:** Darren Interactive Portfolio  
* **Author:** Johanes Darren Yehuda  
* **Stack:** Next.js (Frontend), Vercel (Hosting), Google Sheets (Headless CMS)  
* **Aesthetic:** High-contrast monochromatic, film grain, avant-garde editorial.

## **1\. OVERVIEW & GOALS**

### **1.1 Proposed Solution**

An avant-garde, highly interactive web portfolio deployed on Vercel. It features fluid page transitions, complex hover states, and a split-screen editorial design. Content is driven entirely by a zero-cost custom CMS built on Google Sheets and Google Apps Script (GAS), allowing instant content updates without touching the codebase.

### **1.2 MVP Boundary**

* **In-Scope (Phase 1):** Google Sheets API integration (GET data), Homepage, About, Skills, Experience, Projects Grid, basic page transitions, and full mobile responsiveness.  
* **Out-of-Scope (Phase 1):** Dark/Light mode toggle (focusing purely on the high-contrast B\&W aesthetic for now), 3D WebGL rendering, authentication/login systems.

## **2\. TECHNICAL ARCHITECTURE**

### **2.1 Tech Stack**

* **Frontend Framework:** Next.js (App Router) \- For SEO, routing, and fast page loads via Incremental Static Regeneration (ISR).  
* **Styling:** Tailwind CSS \- Utility-first styling for rapid layout development.  
* **Animation Engine:** Framer Motion or GSAP \- For complex transitions, custom cursors, parallax scrolling, and hover reveals.  
* **Backend / API:** Google Apps Script (GAS) \- Runs as a Web App (using doGet) to serve data as JSON.  
* **Database / CMS:** Google Sheets \- One spreadsheet file acting as a relational database via multiple tabs.  
* **Deployment:** Vercel \- Edge caching and automatic CI/CD from GitHub.

### **2.2 System Flow**

\[ Vercel CDN \] \<--- Next.js (ISR Caching) \<--- Fetch API \---\> \[ Google Apps Script \] \<---\> \[ Google Sheets \]

*Note: To avoid hitting Google's rate limits, Next.js will fetch data at build time and revalidate it periodically (e.g., every 1-2 hours) rather than on every single user visit.*

## **3\. DATABASE SCHEMA (GOOGLE SHEETS)**

Create a Google Sheet with the following Tabs (Sheet Names). Row 1 should be the exact column headers below:

* **Tab: Profile** (Key-Value pairs for global text)  
  * key (e.g., name, headline, about\_text, email)  
  * value (e.g., HARPER RUSSO, Engineering & Multimedia Specialist)  
* **Tab: Experience**  
  * id | company | role | period | description  
* **Tab: Projects**  
  * id | title | tags | description | thumbnail\_url (Link to hosted image)  
* **Tab: Skills**  
  * category | percentage | details

## **4\. GLOBAL UI & RESPONSIVITY GUIDELINES**

### **4.1 UI Elements (Persistent)**

* **Background:** Off-white/light gray (like raw paper) or stark black, with a subtle CSS film-grain noise overlay.  
* **Custom Cursor:** A small black dot.  
  * *Hover Interaction:* Expands into a larger translucent circle with mix-blend-mode: difference (inverting colors beneath it).  
* **Marginalia (Borders):** Fixed text rotated 90-degrees on the left/right margins reading: JOHANES DARREN YEHUDA and CREATIVE PRESENTATION.

### **4.2 Mobile Responsivity (Crucial)**

* **Layout Stacking:** All 50/50 split screens on desktop MUST collapse into 100% vertical stacks on mobile devices. (Images on top, text below).  
* **Hover to Touch:** Since mobile has no "hover", cursor interactions must adapt:  
  * Project Grid: Images should be fully visible by default on mobile, or reveal upon a single tap (with a second tap to navigate).  
  * Timelines: Trailing images should fade in when the element scrolls into the center of the viewport (Intersection Observer), rather than waiting for a mouse hover.  
* **Typography Scaling:** The massive "editorial" headers must scale down gracefully using CSS clamp() or Tailwind responsive prefixes (text-4xl md:text-8xl) to prevent horizontal overflow on small screens.

## **5\. SCENE & CONTENT BLUEPRINT**

### **SCENE 1: THE HERO (Landing Page)**

**Layout:** 50/50 Vertical Split Screen (Stacks vertically on mobile).

* **Left Half (Visual):** High-contrast, black-and-white portrait of Darren working in a lab or at a laptop.  
  * *Animation:* Image slowly scales up (Parallax effect) as the user scrolls down.  
* **Right Half (Text):**  
  * **Header (Massive Typography):** ENGINEERING & MULTIMEDIA SPECIALIST.  
  * **Sub-text (Small, clean font):** "Versatile professional blending laboratory analysis, digital product architecture, and fast-paced operational workflows."  
  * **Call to Action:** \[ SCROLL TO EXPLORE \] (Blinking or fading slowly).

### **SCENE 2: ABOUT & VISION**

**Layout:** Text-heavy, editorial column style. A macro "breathing room" image breaks up the text.

* **Headline:** ABOUT ME.  
* **Body Copy:** "I am a detail-oriented professional with a unique blend of experience spanning laboratory analysis, multimedia production, and operational management. I focus on cross-functional collaboration and optimizing workflows to deliver high-quality, timely results. My goal is to drive innovation and continuous improvement in every environment I step into."  
* **Vision/Mission Block:**  
  * *Vision:* "To bridge the gap between technical system architecture and compelling creative storytelling."  
  * *Mission:* "To engineer platforms and curate media that elevate user experiences and streamline complex operations."  
  * *Visual Note:* Subtle prismatic/rainbow light leak overlays across the text box.

### **SCENE 3: THE TECHNICAL ARSENAL (Skills)**

**Layout:** Minimalist Grid with Infographics.

* **Animation Note (In-View):** As this section scrolls into view, very thin, minimalist radial charts (circles) draw themselves to indicate proficiency percentages.  
* **Skill Block 1:** Technical & Development (90%) \- Coding, Software Development, Wireframing, Prototyping.  
* **Skill Block 2:** Creative & Multimedia (85%) \- Video Editing, Photography, Creative Writing, Content Curation.  
* **Skill Block 3:** Management & Operations (90%) \- Project Planning, Workflow Optimization, Cross-functional Collaboration, Quality Control.

### **SCENE 4: PROFESSIONAL EXPERIENCE**

**Layout:** A vertical timeline, designed like a table of contents in a fashion magazine.

* **Hover/Scroll Interaction:** Desktop: Hovering reveals a related image following the mouse. Mobile: Image fades in when the item hits the center of the screen.  
* **Item 01:** LAB MEMBER — KO+LAB (JAN 2025 \- PRESENT)  
  * *Detail:* Executed precise experiments, optimized sample prep procedures, and analyzed data trends to inform strategic R\&D directions.  
* **Item 02:** MULTIMEDIA SPECIALIST — DREAMLAND (APR 2023 \- APR 2024\)  
  * *Detail:* Curated social content, streamlined content workflows, and accelerated time-to-publish without compromising quality.  
* **Item 03:** KITCHEN OPERATIONS — SEROJA BAKE & PULLMAN (SEP 2022 \- PRESENT)  
  * *Detail:* Mastered fast-paced operational workflows, inventory auditing, and strict quality control under pressure.

### **SCENE 5: SELECTED PROJECTS (The Grid)**

**Layout:** A sharp 4-quadrant masonry grid. Images are initially obscured or highly desaturated (Fully visible on mobile).

* **Hover Interaction:** Hovering over a grid box snaps the image into full color/brightness and reveals the project description overlaid on top.  
* **Project 01:** ComputerVision Presence at Sentra Kreasi (Machine Learning/Computer Vision)  
* **Project 02:** KITASOHIB (Project Manager/ Full Stack)  
* **Project 03:** Bestari Project (IoT / Hardware Integration)  
* **Project 04:** MULTIMEDIA AWARDS (Videography / Photography)

### **SCENE 6: GET IN TOUCH (Footer)**

**Layout:** Massive, screen-filling typography.

* **Text:** Blessed With The (Line break) BEST.  
* **Links (Bottom corner, small font):** johanesdarren13@gmail.com | \+62 823 2090 8035 | IG: @jodarren\_  
* **Animation:** The text "BEST" features a subtle, slow color shift or a kinetic typography wave when hovered.