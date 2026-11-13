# **Product Requirements Document (PRD)**

## **Document Info**

| Field | Value |
| :---- | :---- |
| **Project Name** | JagoRoute |
| **Version** | v1.0 |
| **Status** | Draft |
| **Author** | Darren |
| **Team** | IoT & Backend Engineering |
| **Created** | 10th August 2026 |
| **Last Updated** | 10th August 2026 |
| **Target Launch** | 11th August 2026 |

## **1\. Overview**

### **1.1 Problem Statement**

**Core Pain Points:**

* IoT engineers deal with highly fragmented hardware APIs, each with different structures, IPs, and authentication methods.  
* Software developers struggle to integrate multiple raw hardware APIs directly into their applications, leading to messy, hard-to-maintain codebase architectures.  
* There is no centralized platform to monitor, group, and manage which hardware APIs are actively being used by the software team.

### **1.2 Proposed Solution**

JagoRoute is a centralized API management and routing platform specifically built for IoT hardware. It allows IoT engineers to collect and register raw APIs from various hardware devices, group them logically, and generate a clean, unified new API endpoint (with access keys) that software engineers can easily plug into their application's .env files.

### **1.3 Value Proposition**

| For | Who | We offer | Unlike | Because |
| :---- | :---- | :---- | :---- | :---- |
| Startup IoT & Software Teams | struggle with connecting fragmented hardware to software apps | JagoRoute | manual API gateway setups or AI-focused routers (like 9router) | it is purpose-built to collect, group, and generate unified endpoints specifically for hardware APIs. |

### **1.4 Competitive Landscape**

| Competitor | Their Strengths | Their Weaknesses | Our Differentiation |
| :---- | :---- | :---- | :---- |
| 9router | Established, great for AI APIs | Not optimized or intended for hardware/IoT APIs | 100% focused on IoT device APIs and hardware networking |
| Postman / Kong | Powerful, enterprise-grade gateways | Too complex, steep learning curve, general-purpose | Simple, built specifically for internal team collaboration between IoT and Software devs |
| Manual / Custom Wrappers | Highly customizable | Time-consuming, error-prone, hard to scale | Automated grouping and .env key generation out of the box |

**Positioning Statement:**

> "JagoRoute is an IoT API Router for engineering teams who want to seamlessly connect hardware to software. Unlike traditional API gateways or manual wrappers, we provide an instant way to collect, group, and generate unified .env-ready endpoints specifically for hardware."

### **1.5 Monetization Model**

**Business Model:** N/A — Internal Tool *(Can be adapted to SaaS later)*

*Note: Since this is currently intended to help your startup's internal IoT engineers, monetization is out of scope for the MVP. Focus is on utility and integration speed.*

### **1.6 Assumptions**

| ID | Assumption | Impact if Wrong | Verified By |
| :---- | :---- | :---- | :---- |
| A-01 | Primary users will access the platform via Web Dashboard (Desktop) | Need to build a mobile app, delaying timeline | User feedback |
| A-02 | Hardware APIs are accessible via HTTP/REST (not just MQTT/TCP) | Need to build protocol translators | Tech Lead |
| A-03 | The backend will be hosted on the cloud, routing to internet-facing IoT devices | Requires VPN or local tunneling if devices are strictly local | Architecture review |

## **2\. Goals & Success Metrics**

### **2.1 Goals (In Scope)**

* \[ \] Allow IoT engineers to input and save individual hardware API endpoints.  
* \[ \] Enable the grouping of multiple hardware APIs into a single, unified "Route".  
* \[ \] Generate secure API keys to be used in the software team's .env files.

### **2.2 Non-Goals (Out of Scope)**

* Protocol translation (e.g., MQTT to HTTP) is not in this version; MVP focuses on REST-to-REST routing.  
* Public monetization or SaaS billing systems are delayed to Phase 3\.

### **2.3 MVP Boundary**

#### **INCLUDED in MVP (Must be completed before launch):**

| Feature | Reason for MVP |
| :---- | :---- |
| Authentication | Security gate, isolates projects per team/user |
| Hardware API Collection | Core value: needed to ingest the raw IoT data |
| Route/Group Generator | Core value: the "router" aspect of the app |
| API Key Generation | Core value: required for the software team to connect via .env |

#### **EXCLUDED from MVP (Delayed to next iteration):**

| Feature | Reason for Delay | Target Phase |
| :---- | :---- | :---- |
| MQTT / WebSocket Support | Complex to implement routing, sticking to HTTP REST first | Phase 2 |
| Advanced Rate Limiting | Not critical for an internal startup tool | Phase 2 |

### **2.4 Product Metrics (Business KPI)**

| Metric | Baseline | Target (30 days) | Target (90 days) | Measurement |
| :---- | :---- | :---- | :---- | :---- |
| Active Projects / Routes | \- | 10 routes | 30 routes | DB count |
| API Calls Routed | \- | \> 1,000/day | \> 10,000/day | API Gateway Analytics |
| Time to integrate new HW | \> 2 days | \< 4 hours | \< 1 hour | Team interviews |

### **2.5 Technical Metrics (Engineering KPI)**

| Metric | Target | Measurement |
| :---- | :---- | :---- |
| Router Response Overhead | \< 50ms added | APM / structured logging |
| Backend Uptime | \> 99.9% | Uptime monitor |
| API Error Rate (5xx) | \< 0.5% | Server monitoring |

## **3\. User & Stakeholder**

### **3.1 Target Users**

#### **Persona 1: IoT Engineer (The Provider)**

Name         : Hardware Halim  
Role         : IoT Engineer  
Tech Savvy   : High  
Goals        : Wants a simple place to dump all the APIs generated by his ESP32s and Raspberry Pis.  
Frustrations : Tired of explaining how each distinct hardware IP and auth works to the web team.  
Device       : Web / Desktop  
Context      : Setting up devices in the lab and configuring them on the platform.

#### **Persona 2: Software Engineer (The Consumer)**

Name         : Frontend Fitri  
Role         : Software Developer  
Tech Savvy   : High  
Goals        : Wants a single URL and one API key to fetch data from all hardware.  
Frustrations : Managing 15 different IP addresses and auth protocols in her Next.js app.  
Device       : Web / Desktop  
Context      : Writing code and pasting JagoRoute URLs into her \`.env.local\`.

### **3.2 Stakeholders**

| Role | Name/Team | Interest |
| :---- | :---- | :---- |
| Product Owner | \[Your Name\] | Feature decisions and prioritization |
| Tech Lead | \[Name\] | Architecture and tech stack decisions |
| IoT / HW Team | \[Name\] | Ease of hardware API input |
| Software Team | \[Name\] | Reliability and speed of the generated routes |

### **3.3 RACI Matrix**

| Activity | Product Owner | Tech Lead | Developer | Designer | QA |
| :---- | :---- | :---- | :---- | :---- | :---- |
| Define requirements | A | C | C | C | I |
| Prioritize MVP scope | A | C | I | I | I |
| Architecture decisions | C | A | C | I | I |
| Backend implementation | I | C | A | I | I |
| Frontend implementation | I | C | A | R | I |

## **4\. Features & Requirements**

### **4.1 Feature Priority (MoSCoW)**

| Priority | Label | Meaning |
| :---- | :---- | :---- |
| P0 | **Must Have** | Mandatory — MVP cannot launch without this |
| P1 | **Should Have** | Important, but can launch Phase 1 without it |
| P2 | **Could Have** | Nice-to-have, backlog |
| P3 | **Won't Have** | Skipped for now |

### **4.2 Feature List**

| ID | Feature | Priority | Tier | Status | PIC | Notes |
| :---- | :---- | :---- | :---- | :---- | :---- | :---- |
| F-01 | Auth / Login | P0 | Free | Todo | \- | Email \+ Password |
| F-02 | Workspace Dashboard | P0 | Free | Todo | \- | View total routes and hardware |
| F-03 | Hardware API Registry | P0 | Free | Todo | \- | Add raw device IP/URLs |
| F-04 | Route Builder (Group) | P0 | Free | Todo | \- | Map hardware endpoints to a unified route |
| F-05 | API Key Manager | P0 | Free | Todo | \- | Generate keys for .env integration |
| F-06 | Request Logs | P1 | Free | Backlog | \- | View traffic passing through the router |

### **4.3 Functional Requirements**

#### **F-03: Hardware API Registry**

**Description:** User can register raw hardware endpoints.

**Requirements:**

* \[ \] User can add a name, base URL/IP, and description.  
* \[ \] User can specify if the hardware requires custom headers (e.g., Basic Auth for a camera).

**Acceptance Criteria:**

Scenario: Add new hardware API successful  
  GIVEN user is on the hardware registry page  
  WHEN user enters "ESP32 Sensor A" and IP "http://192.168.1.50:8080"  
  THEN the hardware is saved to the dashboard  
  AND available to be selected in the Route Builder

#### **F-04: Route Builder**

**Description:** Group APIs into a single endpoint.

**Requirements:**

* \[ \] User can create a Route (e.g., /api/jago/sensors).  
* \[ \] User can attach multiple registered hardware endpoints to this route.  
* \[ \] The system generates a unified URL for this route.

**Acceptance Criteria:**

Scenario: Generate Unified Route  
  GIVEN user has registered 3 hardware sensors  
  WHEN user creates a route named "All Sensors" and attaches the 3 hardware  
  THEN JagoRoute provides a single endpoint "https://jago.route/v1/all-sensors"

## **5\. Technical Architecture**

### **5.1 Tech Stack**

| Layer | Technology | Version | Notes |
| :---- | :---- | :---- | :---- |
| **Frontend** | Next.js / React | 14.x | Web Dashboard (Best for dev tools) |
| **Backend** | FastAPI | 0.110+ | REST API & High-performance Router |
| **Database** | PostgreSQL | 15+ | Primary data store |
| **Cache** | Redis | 7+ | Session, rate limiting, routing cache |
| **Auth** | JWT | \- | Access \+ refresh token |
| **Deployment** | Docker / VPS | \- | Staging & Production |

### **5.2 System Architecture**

\+-------------------------------------------------------------+  
|                        CLIENT LAYER                         |  
|     Software App (via .env)      |    Web Dashboard         |  
\+---------------------+-----------+-------------------------+--+  
                      |  HTTPS / REST  
\+---------------------v-------------------------------------------+  
|                     API GATEWAY / JagoRoute                     |  
|          (Auth Verification, Rate Limiting, Route Mapping)      |  
\+---------------------+-------------------------------------------+  
                      |  
\+---------------------v-------------------------------------------+  
|                    FASTAPI ROUTER LAYER                         |  
|   Translates incoming JagoRoute request to Hardware requests    |  
\+------+-------------------------------------------+-------------+  
       |                     |                     |  
  \+----v----+          \+-----v-----+         \+-----v-----+  
  |HW API 1 |          | HW API 2  |         | HW API 3  |  
  |(ESP32)  |          |(Raspberry)|         |(Camera)   |  
  \+---------+          \+-----------+         \+-----------+

### **5.3 Database Schema**

#### **DDL Schema (Abridged):**

\-- TABLE: hardware\_endpoints  
CREATE TABLE hardware\_endpoints (  
    id              UUID            PRIMARY KEY DEFAULT gen\_random\_uuid(),  
    user\_id         UUID            NOT NULL REFERENCES users(id),  
    name            VARCHAR(100)    NOT NULL,  
    base\_url        VARCHAR(255)    NOT NULL,  
    auth\_headers    JSONB           NULL,  
    status          VARCHAR(30)     DEFAULT 'active',  
    created\_at      TIMESTAMP       DEFAULT NOW()  
);

\-- TABLE: routes  
CREATE TABLE routes (  
    id              UUID            PRIMARY KEY DEFAULT gen\_random\_uuid(),  
    user\_id         UUID            NOT NULL REFERENCES users(id),  
    route\_path      VARCHAR(100)    NOT NULL UNIQUE, \-- e.g., 'all-sensors'  
    description     TEXT            NULL,  
    created\_at      TIMESTAMP       DEFAULT NOW()  
);

\-- TABLE: route\_mappings (Many-to-Many joining routes and hardware)  
CREATE TABLE route\_mappings (  
    id              UUID            PRIMARY KEY DEFAULT gen\_random\_uuid(),  
    route\_id        UUID            NOT NULL REFERENCES routes(id) ON DELETE CASCADE,  
    hardware\_id     UUID            NOT NULL REFERENCES hardware\_endpoints(id),  
    target\_path     VARCHAR(100)    NOT NULL, \-- e.g., '/temp'  
    method          VARCHAR(10)     DEFAULT 'GET'  
);

\-- TABLE: api\_keys  
CREATE TABLE api\_keys (  
    id              UUID            PRIMARY KEY DEFAULT gen\_random\_uuid(),  
    user\_id         UUID            NOT NULL REFERENCES users(id),  
    key\_hash        VARCHAR(255)    NOT NULL UNIQUE,  
    name            VARCHAR(100)    NOT NULL, \-- e.g., 'Production Server Key'  
    created\_at      TIMESTAMP       DEFAULT NOW()  
);

#### **ERD (Mermaid):**

erDiagram  
    users ||--o{ hardware\_endpoints : "registers"  
    users ||--o{ routes : "creates"  
    users ||--o{ api\_keys : "generates"  
    routes ||--o{ route\_mappings : "contains"  
    hardware\_endpoints ||--o{ route\_mappings : "mapped to"

### **5.4 API Contract (Router Example)**

#### **Endpoint: GET /gateway/v1/{route\_path}**

**Description:** The main endpoint utilized by the Software Engineering team (placed in their .env). JagoRoute intercepts this, finds the mapped hardware, fetches data from the hardware, and returns the aggregated data.

**Auth Required:** Yes (Bearer Token \- generated via API Key Manager)

**Headers:**

| Header | Value | Required |
| :---- | :---- | :---- |
| Authorization | Bearer {jago\_api\_key} | Yes |

**Response 200 (Aggregated Hardware Data):**

{  
  "status": "success",  
  "route": "all-sensors",  
  "data": {  
    "esp32\_sensor\_a": {  
      "temperature": 24.5,  
      "humidity": 60  
    },  
    "raspberry\_pi\_1": {  
      "cpu\_load": "45%",  
      "status": "online"  
    }  
  }  
}

## **6\. Coding Standards & Git Workflow**

### **6.1 Backend Standards (Python / FastAPI)**

* **Clean Architecture:** Separate concerns (routers, services, repositories).  
* **Type Annotations:** All functions must have type hints.  
* **Proxying Data:** Use asynchronous HTTP clients (like httpx) inside the router logic so JagoRoute doesn't block while waiting for hardware to respond.

### **6.2 Frontend Standards (React / Next.js)**

* **Components:** Functional components with React Hooks.  
* **State:** React Context or Zustand for global state.  
* **Styling:** Tailwind CSS.

### **6.3 Git Workflow**

* main (Production)  
* develop (Staging)  
* feature/\[F-ID\]-\[desc\]  
* **Conventional Commits:** feat(router): add grouping capability

## **7\. Dependencies & Risks**

### **7.1 External Dependencies**

* Network accessibility: Hardware devices must be reachable by the JagoRoute backend server (e.g., on the same VPN, local network, or exposed via static IP/tunneling like ngrok).

### **7.2 Risks & Mitigations**

| Risk | Impact | Mitigation |
| :---- | :---- | :---- |
| Hardware timeout delays software response | High | Implement strict timeouts in FastAPI (httpx.AsyncClient(timeout=3.0)). Return partial data if one device fails. |
| Software team exposes API Key | Medium | Allow easy revoking and regenerating of API keys in the dashboard. |

