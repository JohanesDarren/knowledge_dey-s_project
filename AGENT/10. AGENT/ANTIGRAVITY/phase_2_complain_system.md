# Phase 2: Complain System Implementation

## Overview
This phase focuses on building the channels and interfaces where users can submit their issues and complaints.

## Tasks
- **Ticket:** Build a ticketing system where users can create a ticket, track its status (Open, In Progress, Resolved), and communicate with support.
- **WA (WhatsApp):** Integrate a WhatsApp API or provide a direct WhatsApp link/button for users to complain via WA.
- **Email:** Set up email integration for receiving and responding to user complaints.
- **Article:** Create a Help Center or FAQ article section to deflect common complaints before users need to create a ticket.

## Requirements
- The UI must have clear entry points for Support/Complaints.
- The ticket system needs frontend forms and backend CRUD operations.
- WhatsApp and Email links must be configured with predefined support contact details.
- The Article section requires a CMS or simple text-rendering view to display helpful guides.

## Current Condition of the App (at `D:\1. ASET JAGOAI\2. VIBE CODED\jagoaischool`)
- **Status:** The app is a working Vite project with `src/` (frontend) and `server/` (backend).
- **Action Required:** Build new React components in `src/components/complaints` and set up API routes in `server/routes/complaints`. Verify if any ticketing/support UI or article system already exists before building from scratch.
