# Phase 1: Core System & Requirements (Planning & Database)

## Overview
Before building user-facing features, we need to ensure the underlying data structures can support the feedback and complaint flows. This phase focuses on database schema and core requirement logic.

## Tasks
- **Database Schema:** Design tables/collections for `Complaints`, `Ratings`, `Feedbacks`, and `ECOL`.
- **ECOL Requirement Logic:** Plan the backend logic to enforce "Sebelum sertif harus isi ECOL" (Before getting a certificate, a user must fill out ECOL).

## Requirements
- The database must securely store user complaints (from Ticket, WA, Email, Article interactions).
- The database must store rating scores (1-5) and feedback texts.
- There must be a flag/status field on the user or course progress model to track if ECOL has been completed.
- The certificate generation endpoint must query the ECOL completion status before issuing a certificate.

## Current Condition of the App (at `D:\1. ASET JAGOAI\2. VIBE CODED\jagoaischool`)
- **Status:** The app is an initialized full-stack Vite project. It contains a `server/` directory for the backend and a `src/` directory for the frontend.
- **Action Required:** Inspect the backend database ORM setup (in `server/`) to inject the new schemas for Complaints, Ratings, and ECOL.
