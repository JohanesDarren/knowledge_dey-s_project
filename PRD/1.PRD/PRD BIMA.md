# **Product Requirements Document (PRD)**

## **Document Info**

| Field | Value |
| :---- | :---- |
| **Project Name** | Sorghum AI Nutritionist (Mobile RAG) |
| **Version** | v1.0 |
| **Status** | Draft |
| **Author** | Darren |
| **Team** | Darren & Salman (Mobile Team) |
| **Created** | September 09, 2026 |
| **Last Updated** | September 09, 2026 |
| **Target Launch** | TBD |

## **1\. Overview**

### **1.1 Problem Statement**

> Housewives, caregivers, and nutritionists often struggle to find specific, nutritionally appropriate recipes using local, sustainable ingredients like sorghum. Generic recipe platforms do not cater to the highly specific dietary needs of vulnerable or specialized demographics (e.g., toddlers, pregnant women, elderly, or children with special needs).

**Core Pain Points:**

* Lack of personalized recipes based on specific health conditions or age groups.  
* Difficulty in parsing complex nutritional guidelines (WHO/Ministry of Health) into actionable daily meals.  
* Need for transparent AI reasoning to ensure the generated recipes are trustworthy and safe for sensitive groups (like toddlers or special needs children).

### **1.2 Proposed Solution**

A mobile chatbot application that acts as a personalized Sorghum recipe generator. By combining user-defined nutritional profiles with a Retrieval-Augmented Generation (RAG) AI engine (hosted on Kroombox), the app delivers highly targeted, safe, and easily actionable sorghum-based recipes, complete with transparent AI reasoning.

### **1.3 Value Proposition**

| For | Who | We offer | Unlike | Because |
| :---- | :---- | :---- | :---- | :---- |
| Housewives & Caregivers | Need healthy, demographic-specific meals | Sorghum AI Nutritionist | Standard recipe apps (e.g., Cookpad) | We dynamically generate recipes using RAG grounded in official nutritional guidelines, tailored to specific family profiles. |

### **1.4 Competitive Landscape**

| Competitor | Their Strengths | Their Weaknesses | Our Differentiation |
| :---- | :---- | :---- | :---- |
| Standard Recipe Apps (Cookpad, Shafnat's Web App) | Large database, categorized by food type (snacks, bread) | No personalization based on health/demographic needs | Dynamically creates recipes tailored to exact age groups and special needs. |
| Generic AI (ChatGPT) | Highly flexible, fast | May hallucinate recipes; lacks domain-specific grounding in official local health guidelines | Grounded in 24 specific nutritional and sorghum research documents via RAG. |

**Positioning Statement:**

> "Sorghum AI Nutritionist is a personalized RAG-based recipe assistant for caregivers and housewives who want to prepare healthy sorghum meals for specific demographics, unlike generic recipe apps that offer one-size-fits-all solutions, we generate dynamic, medically-grounded recipes tailored to exact user profiles."

### **1.5 Monetization Model**

**Business Model:** N/A — Academic/Research Prototype

*Note: The current MVP is focused on proving the technical integration and user experience. Monetization (if any) is deferred to future phases.*

### **1.6 Assumptions**

| ID | Assumption | Impact if Wrong | Verification By |
| :---- | :---- | :---- | :---- |
| A-01 | Users require persistent profiles to avoid re-entering demographic data. | If false, we can rely solely on local SQLite/MMKV without Supabase Auth. | User research / Feedback |
| A-02 | The Kroombox RAG API supports streaming (SSE) and parameter injection. | We would need to handle long polling or UI loading states differently. | API testing via Sandbox |
| A-03 | Supabase will handle all persistent database and auth needs securely. | Backend architecture would need a complete redesign. | Tech Stack confirmation |

## **2\. Goals & Success Metrics**

### **2.1 Goals (In Scope)**

* \[x\] Provide a seamless Chatbot UI (Dapur Tanya) on mobile.  
* \[x\] Integrate Supabase for user authentication and profile management (saving demographic parameters).  
* \[x\] Successfully connect to the Kroombox RAG API to fetch tailored recipes based on injected demographic data.  
* \[x\] Provide a toggle for users to view or hide the AI's "Reasoning/Thinking" process.

### **2.2 Non-Goals (Out of Scope)**

* Web version development (handled by Shafnat).  
* Direct document ingestion/upload from the mobile app (handled via Web Admin Dashboard).  
* Social sharing or community recipe rating features.

### **2.3 MVP Boundary**

#### **IN MVP (Must be completed before launch):**

| Feature | Reason for Inclusion |
| :---- | :---- |
| Supabase Auth | Required to save user profiles and chat history persistently. |
| Target Profile Setup | Core differentiation factor (Toddler, Elderly, Special Needs, etc.). |
| RAG Chat Interface | The primary interaction method for recipe generation. |
| AI Parameter Controls | Essential for transparency (Reasoning toggle). |

#### **OUT of MVP (Deferred to next iteration):**

| Feature | Reason for Deferral | Target Phase |
| :---- | :---- | :---- |
| Push Notifications | Not critical for core recipe generation loop. | Phase 2 |
| Offline Mode for Chat | RAG AI requires active internet connection. | N/A |
| Export Recipe to PDF | Can use basic copy-to-clipboard for now. | Phase 2 |

### **2.4 Product Metrics (Business KPI)**

| Metric | Target (30 Days) | How to Measure |
| :---- | :---- | :---- |
| Daily Active Users (DAU) | \> 50 users | Supabase Analytics / PostHog |
| Feature Adoption (Profile Setup) | \> 80% of logged-in users | Event tracking |
| RAG Query Success Rate | \> 95% | Kroombox Logs / App Sentry |

### **2.5 Technical Metrics (Engineering KPI)**

| Metric | Target | How to Measure |
| :---- | :---- | :---- |
| App Cold Start Time | \< 2 seconds | React Native Performance Profiler (Hermes) |
| API Response Time (RAG Time to First Token) | \< 2000ms | APM / Network Profiler |
| App Crash Rate | \< 0.1% | Sentry |

## **3\. User & Stakeholder**

### **3.1 Target Users**

#### **Persona 1: The Health-Conscious Mother**

Name         : Rina  
Age          : 32  
Occupation   : Housewife  
Tech Savvy   : Medium  
Goals        : Wants to cook nutritious meals for her 8-year-old child and elderly mother using local Sorghum.  
Frustrations : Standard recipes are often unhealthy or don't consider her mother's dietary restrictions.  
Device       : Android Smartphone  
Context      : Using the app in the kitchen before meal prep.

### **3.2 Stakeholders**

| Role | Name/Team | Interest |
| :---- | :---- | :---- |
| Product Owners & Devs | Darren, Salman | End-to-end mobile app delivery and architecture. |
| RAG API Engineer | Faisal | API stability, prompt injection accuracy, system load. |
| Web Counterpart | Shafnat | API consistency and ecosystem alignment. |

### **3.3 RACI Matrix**

| Activity | Darren | Salman | Faisal | Shafnat |
| :---- | :---- | :---- | :---- | :---- |
| Define Mobile Requirements | A | R | C | I |
| Mobile Architecture (Supabase/RN) | R | A | C | I |
| RAG API Maintenance & Uptime | I | I | A | I |
| API Payload Contract Design | C | C | A | I |

## **4\. Features & Requirements**

### **4.1 Feature Priority (MoSCoW)**

| Priority | Label | Meaning |
| :---- | :---- | :---- |
| P0 | **Must Have** | Required for MVP launch. |
| P1 | **Should Have** | Important, but MVP can function without it. |
| P2 | **Could Have** | Nice-to-have, backlog. |

### **4.2 Feature List**

| ID | Feature | Priority | Tier | Status | PIC | Notes |
| :---- | :---- | :---- | :---- | :---- | :---- | :---- |
| F-01 | Auth (Supabase) | P0 | Free | Todo | Mobile Team | Email/Password & Guest Mode |
| F-02 | Profile Management | P0 | Free | Todo | Mobile Team | Save demographic data (Age, Conditions) |
| F-03 | Dapur Tanya (Chatbot) | P0 | Free | Todo | Mobile Team | SSE Streaming from Kroombox |
| F-04 | AI Settings Toggle | P0 | Free | Todo | Mobile Team | Show/Hide Reasoning process |
| F-05 | Chat History | P1 | Free | Todo | Mobile Team | Saved via Supabase |

### **4.3 Functional Requirements**

#### **F-01: Authentication & Guest Mode**

**Description:** Users can use the app temporarily via local storage or log in to save data permanently.

**Requirements:**

* \[x\] Guest mode utilizes local storage (MMKV/SQLite via Hermes) for temporary chat and parameters.  
* \[x\] Authenticated mode uses Supabase Auth (Email/Password).  
* \[x\] Data synchronization: If a guest logs in, local profile settings are pushed to the Supabase database.

**Acceptance Criteria:**

Scenario: Guest user uses the app  
  GIVEN the user opens the app for the first time  
  WHEN they choose "Use without account"  
  THEN they are directed to the Chat screen  
  AND their AI settings are saved locally via MMKV

Scenario: User logs in successfully  
  GIVEN the user has a valid Supabase account  
  WHEN they enter correct credentials  
  THEN they are directed to the Dashboard  
  AND an active Supabase session is established

#### **F-03: Dapur Tanya (Chatbot UI)**

**Description:** The core chat interface connecting to the RAG API.

**Requirements:**

* \[x\] Input field for ingredients.  
* \[x\] Under-the-hood prompt injection: The app automatically appends the user's selected demographic profile to the chat payload before sending it to the API.  
* \[x\] Handle Server-Sent Events (SSE) for streaming text responses (Token-by-token rendering).  
* \[x\] Render Markdown in the chat bubbles (for bolding, lists in recipes).

**Acceptance Criteria:**

Scenario: Sending a recipe request with parameters  
  GIVEN the user has set their profile to "Toddler, 3 years old"  
  WHEN they type "I have chicken and sorghum" and press send  
  THEN the app constructs a payload combining the query and the profile  
  AND streams the RAG response back to the UI seamlessly

## **5\. Technical Architecture**

### **5.1 Tech Stack**

| Layer | Technology | Version | Description |
| :---- | :---- | :---- | :---- |
| **Mobile Client** | React Native (Expo) | 50.x+ | Frontend framework, Native JS. |
| **JS Engine** | Hermes | Built-in | Optimized JS engine for Android. |
| **Backend & DB** | Supabase | Latest | PostgreSQL, Authentication, Row Level Security (RLS). |
| **Local Storage** | react-native-mmkv | 2.x | Extremely fast synchronous local storage (for Guest Mode & Settings). |
| **AI Integration** | Kroombox RAG API | v1 | External FastAPI hosted by Faisal. |
| **State Mgmt** | Zustand | 4.x | Lightweight state management for chat & profile. |

### **5.2 System Architecture**

\+-------------------------------------------------------------+  
|                        MOBILE CLIENT                        |  
|       React Native (Android .apk) running on Hermes         |  
|  \[ MMKV Local Storage \] \<--\> \[ Zustand State Manager \]      |  
\+---------------------+---------------------------+-----------+  
                      |                           |  
            (Auth & User Data)            (RAG Chat Stream)  
             REST / WebSockets             SSE (Server-Sent Events)  
                      |                           |  
\+---------------------v-------+       \+-----------v---------------+  
|          SUPABASE           |       |      KROOMBOX API         |  
|  \- PostgreSQL Database      |       |  \- FastAPI                |  
|  \- Supabase Auth            |       |  \- LangChain / RAG Engine |  
|  \- Row Level Security (RLS) |       |  \- LLM Model              |  
\+-----------------------------+       \+---------------------------+

### **5.3 Database Schema (Supabase / PostgreSQL)**

#### **Design Decisions:**

* **Supabase native auth:** auth.users is managed by Supabase. We create a public.profiles table linked via trigger.  
* **Row Level Security (RLS):** Enabled on all public tables to ensure users can only read/write their own data.

#### **DDL Schema:**

\-- \================================================================  
\-- TABLE: profiles (Demographic settings)  
\-- \================================================================  
CREATE TABLE profiles (  
    id UUID PRIMARY KEY REFERENCES auth.users(id) ON DELETE CASCADE,  
    full\_name VARCHAR(255),  
    target\_age\_group VARCHAR(50), \-- e.g., 'Balita', 'Anak SD', 'Lansia'  
    special\_condition VARCHAR(50), \-- e.g., 'Bumil', 'Busui', 'ABK', 'Non-ABK'  
    ai\_reasoning\_enabled BOOLEAN DEFAULT true,  
    created\_at TIMESTAMP WITH TIME ZONE DEFAULT timezone('utc'::text, now()) NOT NULL,  
    updated\_at TIMESTAMP WITH TIME ZONE DEFAULT timezone('utc'::text, now()) NOT NULL  
);

\-- RLS Policies  
ALTER TABLE profiles ENABLE ROW LEVEL SECURITY;  
CREATE POLICY "Users can view own profile" ON profiles FOR SELECT USING (auth.uid() \= id);  
CREATE POLICY "Users can update own profile" ON profiles FOR UPDATE USING (auth.uid() \= id);

\-- \================================================================  
\-- TABLE: chat\_sessions  
\-- \================================================================  
CREATE TABLE chat\_sessions (  
    id UUID PRIMARY KEY DEFAULT uuid\_generate\_v4(),  
    user\_id UUID NOT NULL REFERENCES auth.users(id) ON DELETE CASCADE,  
    title VARCHAR(255) NOT NULL,  
    created\_at TIMESTAMP WITH TIME ZONE DEFAULT timezone('utc'::text, now()) NOT NULL  
);

ALTER TABLE chat\_sessions ENABLE ROW LEVEL SECURITY;  
CREATE POLICY "Users can manage own sessions" ON chat\_sessions FOR ALL USING (auth.uid() \= user\_id);

\-- \================================================================  
\-- TABLE: chat\_messages  
\-- \================================================================  
CREATE TABLE chat\_messages (  
    id UUID PRIMARY KEY DEFAULT uuid\_generate\_v4(),  
    session\_id UUID NOT NULL REFERENCES chat\_sessions(id) ON DELETE CASCADE,  
    role VARCHAR(20) NOT NULL CHECK (role IN ('user', 'assistant', 'system')),  
    content TEXT NOT NULL,  
    reasoning\_content TEXT, \-- Stores the AI's internal thought process if returned by RAG  
    created\_at TIMESTAMP WITH TIME ZONE DEFAULT timezone('utc'::text, now()) NOT NULL  
);

ALTER TABLE chat\_messages ENABLE ROW LEVEL SECURITY;  
CREATE POLICY "Users can manage own messages" ON chat\_messages FOR ALL USING (  
    EXISTS (SELECT 1 FROM chat\_sessions WHERE chat\_sessions.id \= chat\_messages.session\_id AND chat\_sessions.user\_id \= auth.uid())  
);

### **5.4 API Contract (Kroombox RAG Integration)**

Since authentication is handled by Supabase, the mobile app communicates directly with the Kroombox API for AI features.

#### **Endpoint: POST /api/chat (Kroombox)**

**Description:** Main endpoint to generate RAG recipes. Expected to return a streaming response (SSE) as documented in the BIMA Dashboard spec.

**Request Body (Constructed by Mobile App):**

{  
  "messages": \[  
    {  
      "role": "system",  
      "content": "Anda adalah asisten Dapur Sorgum. Buat resep berdasarkan parameter pengguna berikut: Target Umur: \[Anak SD\], Kondisi Khusus: \[ABK\]."  
    },  
    {  
      "role": "user",  
      "content": "Saya punya ayam, selada, dan sorgum. Buatkan resep."  
    }  
  \],  
  "stream": true,  
  "use\_rag": true  
}

**Mobile App Client Implementation (React Native SSE):**

The app must use a library capable of handling SSE in React Native (e.g., react-native-sse or fetch with readable streams) to parse data: {...} chunks in real-time.

## **6\. Coding Standards (React Native / TypeScript)**

### **6.1 General Principles**

* **TypeScript Strict Mode:** All components, Zustand stores, and API responses must have strict interface definitions.  
* **Hook-based Architecture:** Extract business logic (API calls, Supabase interactions) into custom hooks (e.g., useChat.ts, useProfile.ts).  
* **No Inline Styles:** Use StyleSheet.create or a utility-first library (like NativeWind/Tailwind for RN) consistently.

### **6.2 Linting & Formatting**

* **Prettier:** For consistent code formatting.  
* **ESLint:** Configured with eslint-config-universe/native (Expo standard).

// .eslintrc.js  
module.exports \= {  
  extends: \['universe/native'\],  
  rules: {  
    'react-hooks/exhaustive-deps': 'warn',  
    '@typescript-eslint/no-explicit-any': 'error'  
  }  
};

## **7\. Testing Strategy**

### **7.1 Testing Pyramid**

* **Unit Tests (Jest):** Test utility functions (e.g., prompt builder logic combining user input with profile data).  
* **Component Tests (React Native Testing Library):** Ensure chat bubbles render Markdown correctly and reasoning toggles work.  
* **Integration Tests:** Verify Supabase Auth flows (mocking the Supabase client).

### **7.2 Manual QA Scenarios**

* **Streaming Interruptions:** What happens if the network drops while the RAG API is streaming a recipe? (App should gracefully show an error and keep partial text).  
* **Empty State Profile:** Ensure the API handles requests gracefully if the user selects "General/No Specific Profile".

## **8\. UI/UX Requirements**

### **8.1 Screen List**

| ID | Screen | Priority | Notes |
| :---- | :---- | :---- | :---- |
| S-01 | Splash Screen | P0 | Checks Supabase session / Local MMKV state. |
| S-02 | Login / Register | P0 | Supabase Email Auth UI \+ "Continue as Guest". |
| S-03 | Profile Setup (Demographics) | P0 | Dropdowns/Radio buttons for Age Group & Special Conditions. |
| S-04 | Dapur Tanya (Chat Interface) | P0 | Main screen. Includes the AI settings toggle (Show Reasoning). |
| S-05 | Settings | P1 | Logout, edit profile, wipe local data. |

### **8.2 Design References**

* **Theme:** Warm orange gradient (matching the web version "Dapur Sorgum Ceria").  
* **Reasoning Panel:** Must visually mimic the web version's collapsible "Proses Meracik Resep" panel (light background, slightly distinct text style).

## **9\. Definition of Done (DoD)**

* \[ \] All Acceptance Criteria met for MVP features.  
* \[ \] Supabase RLS policies are applied and tested (Users cannot see others' chat history).  
* \[ \] App successfully compiles to an .apk via EAS Build or local Android Studio.  
* \[ \] Chat UI handles SSE streaming without UI stuttering on physical Android devices (Hermes engine verified).  
* \[ \] Demographic parameters are successfully appended to the Kroombox payload under the hood.

> **AI Context Note — BACA INI SEBELUM GENERATE KODE:**

* **Tech Stack:** React Native (TypeScript), Hermes, Zustand, MMKV, Supabase (JS Client).  
* **Architecture:** Mobile App acts as the client. Supabase handles Auth and persistent DB. Kroombox API handles AI generation.  
* **API Integration:** Ensure Server-Sent Events (SSE) parsing is handled correctly for the /api/chat endpoint to provide a streaming typing effect.  
* **Data Privacy:** Never log raw passwords. Ensure Supabase RLS is configured exactly as specified in the schema.