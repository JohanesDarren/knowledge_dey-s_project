# Phase 4: Admin Analytics & Dashboard

## Overview
This phase provides the internal tools for the team to analyze collected feedback, complaint tickets, and ratings.

## Tasks
- **Analisis Rating di Admin:** Create an admin dashboard view to filter, sort, and analyze all course and learning path ratings.
- **Analisis Mentor Masuk di Tentor:** Build an analytics view specifically tailored to mentor/tentor performance, aggregating the ratings they've received from students.

## Requirements
- Admin dashboard must be protected by authentication and role-based access control (RBAC).
- The analytics views should provide average scores, trends, and the ability to read individual qualitative feedback.
- Data fetching must be optimized (e.g., pagination) for large sets of ratings.

## Current Condition of the App (at `D:\1. ASET JAGOAI\2. VIBE CODED\jagoaischool`)
- **Status:** The Vite project has a frontend (`src/`) and backend (`server/`). It is likely there is an existing Admin portal or a structure to add one.
- **Action Required:** Check if an admin dashboard layout exists in `src/pages/admin`. If yes, extend it with new routes for `Rating Analytics` and `Tentor Analytics`. In the `server/`, build aggregation pipelines (e.g., SQL GROUP BY or Mongo aggregations) to serve the analytics data efficiently.
