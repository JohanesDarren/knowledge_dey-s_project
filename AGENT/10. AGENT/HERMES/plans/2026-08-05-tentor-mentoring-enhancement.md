# Tentor Mentoring Module Enhancement Plan

> **For Hermes:** Execute phase-by-phase. Verify each phase before continuing.
> **DO NOT commit or push anything without explicit user permission.**

**Goal:** Rework tentor mentoring pages — remove fake level/total-siswa from Dashboard, add session detail with meeting link input, add blocked-days calendar, rebuild calendar as time-grid (days=columns, hours=rows), and expose calendar on learner side.

**Architecture:** Backend APIs already exist (blocked-days CRUD, calendar endpoint, meeting-link endpoint). Frontend work only — no new DB tables or routes needed.

**Tech Stack:** React 19 + TypeScript + Tailwind v4, i18n (tentor namespace), design.md Section 7 compliance required for ALL new components.

**Branch:** afdikk

---

## Phase 0: Verification (ALWAYS FIRST)

### Task 0.1: Verify current state on disk
- Confirm branch: `git branch --show-current` (should be `afdikk`)
- Confirm dev server starts: `npm run dev`, curl `http://localhost:3005/api/tentor/blocked-days` (should return 401/200)
- Confirm calendar endpoint works: `curl http://localhost:3005/api/mentors/tentor1/calendar`
- Check `git status` — note all uncommitted changes from prior session

### Task 0.2: Read existing files for reference
- `src/tentor/components/dashboard/Dashboard.tsx` — lines 202-205 (level calc), lines 226-230 (KPI tiles with totalStudents)
- `src/tentor/components/consultation/ConsultationSchedule.tsx` — full file
- `src/tentor/components/consultation/ConsultationCard.tsx` — full file
- `src/tentor/components/calendar/MentorCalendar.tsx` — full file
- `src/tentor/components/consultation/SetAvailabilityModal.tsx` — full file (blocked-days section NOT present)
- `src/learner/pages/mentoring/MentorDetail.tsx` — full file
- `server/routes/mentoring.routes.ts` — blocked-days endpoints (lines 174-227), calendar endpoint (lines 229-270)

**Verification:** All files read, all endpoints confirmed working.

---

## Phase 1: Remove Fake Tentor Level & Total Siswa from Dashboard

**Why:** Tentor doesn't have a gamified level system. Level, XP, and "Total Siswa" are fake/placeholder values that mislead the tentor.

### Task 1.1: Remove level bar + XP card from Dashboard

**File:** `src/tentor/components/dashboard/Dashboard.tsx`

**Actions:**
1. Delete the `tentorLevel` / `xpPoints` / `xpNextLevel` / `xpProgressPct` variables (lines ~202-205)
2. Delete the entire "Tentor Level" section (find by searching for `tentorLevel` in JSX — it's the card with XP ring/progress bar)
3. Remove the `totalStudents` KPI tile from `kpiTiles` array (line ~228)

### Task 1.2: Verify tsc

Run: `npx tsc --noEmit` → exit 0

Look for unreachable code or unused variable warnings related to removed vars.

### Task 1.3: Visual verification

Start dev server, navigate to tentor dashboard (`http://localhost:3000/tentor`):
- No "Level" or XP progress ring visible
- No "Total Siswa" KPI tile
- "Total Revenue", "Total Courses", "Avg Rating" tiles still present

---

## Phase 2: Session Detail Page (Tentor Mentoring Tab)

**Why:** Each approved session needs a detail page where tentor can see full info, set the real meeting link (not a placeholder), and manage the session lifecycle.

### Task 2.1: Define SessionDetail types

**File:** `src/tentor/components/consultation/types.ts`

Add to `StudentConsultation`:
```ts
  sessionDate?: string;
  sessionTime?: string;
  details?: string;
  type?: string;
  price?: number;
```

### Task 2.2: Create SessionDetailPage component

**Create:** `src/tentor/components/consultation/SessionDetailPage.tsx`

**Component props:**
```ts
interface SessionDetailPageProps {
  consultation: StudentConsultation;
  onBack: () => void;
  onEditMeetingLink: (id: number, link: string) => void;
  onComplete: (id: number, studentName: string) => void;
}
```

**Layout (design.md Section 7 compliant):**
- Hero banner: white card with student name, badge, status indicator
- Session info card: date, time, duration, topic, details
- Meeting link card (APPROVED only): input field + save button (NOT a placeholder — the tentor types the real link)
- Actions: Complete button (APPROVED), Mark Complete (already completed)
- Rating display (COMPLETED + studentRating present)
- Back button: text-only `← Kembali ke Mentoring`

**Styling rules (ALL must follow Section 7):**
- Cards: `rounded-lg border border-slate-200 shadow-sm`
- Buttons: `rounded text-sm font-semibold`
- Inputs: `rounded border border-slate-200 bg-white`
- Body text: `text-sm font-medium` (NOT `text-[9px] font-mono uppercase tracking-widest`)
- Status badges: `rounded-sm text-xs font-medium`
- Back nav: text-only, no icon, no border, no background

### Task 2.3: Wire SessionDetailPage into ConsultationSchedule

**File:** `src/tentor/components/consultation/ConsultationSchedule.tsx`

Add state: `const [selectedConsultation, setSelectedConsultation] = useState<StudentConsultation | null>(null)`

When `selectedConsultation` is set, render `<SessionDetailPage>` instead of the list.

Add click handler on each `ConsultationCard` (or a "Detail" button on each card) that calls `setSelectedConsultation(item)`.

### Task 2.4: Add "Detail" button to ConsultationCard

**File:** `src/tentor/components/consultation/ConsultationCard.tsx`

Add new prop: `onViewDetail: (id: number) => void`

Add "Lihat Detail" button on every card (all statuses) — small text button at bottom-right.

### Task 2.5: Verify tsc

Run: `npx tsc --noEmit` → exit 0

### Task 2.6: Visual + functional verification

- Open tentor mentoring tab, click "Lihat Detail" on any session
- Verify detail page renders with all fields
- Verify meeting link input saves correctly (curl check)
- Verify Complete button works
- Verify back button returns to list
- Verify design.md Section 7 compliance on all new elements

---

## Phase 3: Blocked Days Calendar UI

**Why:** API exists (`/api/tentor/blocked-days`) but no UI. Tentor needs to block specific dates with reasons. Learner calendar should show these as unavailable.

### Task 3.1: Add "Blocked Days" section to SetAvailabilityModal

**File:** `src/tentor/components/consultation/SetAvailabilityModal.tsx`

Add a new section below the existing availability settings:

**New state:**
```ts
const [blockedDays, setBlockedDays] = useState<Array<{id: string; blockDate: string; reason: string}>>([]);
const [newBlockDate, setNewBlockDate] = useState('');
const [newBlockReason, setNewBlockReason] = useState('');
```

**Fetch blocked days on mount:**
```ts
useEffect(() => {
  if (!isOpen) return;
  fetch('/api/tentor/blocked-days', { credentials: 'include' })
    .then(r => r.json())
    .then(d => { if (Array.isArray(d)) setBlockedDays(d); })
    .catch(() => {});
}, [isOpen]);
```

**UI:**
- Section title: "Blokir Hari" (or i18n key)
- Date input + reason input + "Blokir" button (inline form)
- List of blocked days below: date, reason, delete (X) button

**Add/Delete handlers:**
- Add: POST `/api/tentor/blocked-days` with `{ blockDate, reason }`
- Delete: DELETE `/api/tentor/blocked-days/:id`
- Refresh list after each action

### Task 3.2: Design compliance for new section

- Inputs: `rounded border border-slate-200 bg-white`
- Labels: NOT `text-[10px] font-mono uppercase tracking-widest` → `text-sm font-semibold text-slate-700`
- Blocked-day items: `text-sm font-medium` list items with red X delete button
- Date input type: `date` (native browser picker)
- Buttons: `rounded text-sm font-semibold`

### Task 3.3: Verify

- Open SetAvailabilityModal → blocked days section visible
- Add a blocked day → appears in list, POST returns 201
- Delete a blocked day → removed from list
- Refresh → data persists
- tsc --noEmit → exit 0

---

## Phase 4: Rebuild Calendar as Time-Grid (Days=Columns, Hours=Rows)

**Why:** Current `MentorCalendar` is a simple week view with session cards. User wants a proper time-grid calendar where days are columns and hours are rows, showing sessions and blocked days.

### Task 4.1: Rewrite MentorCalendar.tsx

**File:** `src/tentor/components/calendar/MentorCalendar.tsx` (replace entirely)

**New data fetch — combine sessions + blocked days:**
```ts
useEffect(() => {
  Promise.all([
    fetch('/api/tentor/consultations').then(r => r.json()),
    fetch('/api/tentor/blocked-days').then(r => r.json()),
    fetch(`/api/mentors/${profile.id}/calendar?month=${...}`).then(r => r.json()),
  ]).then(([sessions, blocked, calendar]) => {
    setSessions(sessions.filter(c => c.status === 'APPROVED'));
    setBlockedDays(blocked);
    setCalendarData(calendar);
  });
}, []);
```

**Layout:**
```
┌──────────┬──────────┬──────────┬──────────┬──────────┬──────────┬──────────┐
│ (empty)  │  Sen 17  │  Sel 18  │  Rab 19  │  Kam 20  │  Jum 21  │  Sab 22  │
├──────────┼──────────┼──────────┼──────────┼──────────┼──────────┼──────────┤
│ 08:00    │          │ session  │          │ blocked  │          │          │
├──────────┼──────────┼──────────┼──────────┼──────────┼──────────┼──────────┤
│ 09:00    │ session  │          │ session  │ blocked  │          │          │
├──────────┼──────────┼──────────┼──────────┼──────────┼──────────┼──────────┤
│ ...      │          │          │          │          │          │          │
└──────────┴──────────┴──────────┴──────────┴──────────┴──────────┴──────────┘
```

**Week navigation:** Previous/Next week buttons (existing pattern, keep it)

**Hour range:** 08:00 - 21:00 (14 rows)

**Cell content:**
- Approved session: `bg-indigo-100 border border-indigo-200 rounded p-1` with topic + student name + time, clickable → links to SessionDetailPage
- Blocked day: `bg-red-50 border border-red-200 rounded p-1` with "Diblokir" + reason, non-clickable (or shows reason on hover)
- Empty: nothing

**Styling (Section 7):**
- Grid container: `bg-white rounded-lg border border-slate-200 shadow-sm`
- Day headers: `text-xs font-bold text-slate-500 uppercase tracking-wider`
- Hour labels: `text-xs font-medium text-slate-400`
- Session cells: `rounded border` (NOT `rounded-xl` or `border-2`)
- Week nav buttons: `rounded text-sm font-semibold`

### Task 4.2: Wire calendar to session detail

Clicking a session cell should navigate to `SessionDetailPage`. 

Since `MentorCalendar` is rendered from `TentorApp.tsx` separately from `ConsultationSchedule`, we need shared state. 

**Option A (simplest):** Lift `selectedConsultation` state to `TentorApp.tsx` and pass it down to both components.

**File:** `src/tentor/TentorApp.tsx`

Add state: `const [selectedConsultation, setSelectedConsultation] = useState<any>(null);`

Pass to `ConsultationSchedule`: add prop `onViewDetail={(c) => setSelectedConsultation(c)}`
Pass to `MentorCalendar`: add prop `onViewDetail={(c) => setSelectedConsultation(c)}` and `selectedConsultation`

In `ConsultationSchedule`: when `selectedConsultation` is set, render `SessionDetailPage` instead of list.

### Task 4.3: Verify tsc + visual

- tsc --noEmit → exit 0
- Open Calendar tab → time-grid visible
- Sessions appear on correct day + hour
- Blocked days show as red cells
- Click session → navigates to detail page
- Week navigation works

---

## Phase 5: Learner Calendar View

**Why:** Learner needs to see tentor's calendar (available slots + blocked days) on the mentor detail page before booking.

### Task 5.1: Create LearnerMentorCalendar component

**Create:** `src/learner/pages/mentoring/LearnerMentorCalendar.tsx`

Similar to `MentorCalendar` but read-only (no click-to-detail, no blocked-day management).

**Props:**
```ts
interface LearnerMentorCalendarProps {
  mentorId: string;
  mentorName: string;
  language: 'id' | 'en';
}
```

**Data fetch:**
```ts
fetch(`/api/mentors/${mentorId}/calendar?month=${...}`)
```
This endpoint already returns slots + blocked days.

**Layout:** Same time-grid as tentor calendar but:
- Available slots: `bg-emerald-50 border border-emerald-200` with time
- Booked slots: `bg-indigo-100 border border-indigo-200` with "(Dipesan)"
- Blocked days: `bg-red-50 border border-red-200` with reason
- Clicking an available slot: pre-fills the booking form date/time

### Task 5.2: Embed calendar in MentorDetail.tsx

**File:** `src/learner/pages/mentoring/MentorDetail.tsx`

After the mentor profile section (before the booking form), add:

```tsx
<LearnerMentorCalendar 
  mentorId={mentor.id} 
  mentorName={mentor.name}
  language={language}
/>
```

Add callback: when user clicks an available slot in calendar → auto-fill `sessionDate` and `selectedHour`/`selectedMinute` in the form.

### Task 5.3: Verify tsc + visual

- tsc --noEmit → exit 0
- Open learner mentoring → click a mentor → see calendar below profile
- Calendar shows available slots in green, blocked days in red
- Click available slot → form pre-fills date + time
- Month navigation works

---

## Phase 6: Design Compliance Audit

After all phases, audit every file touched against design.md Section 7:

### Task 6.1: Audit checklist

For each new/modified component, verify:
- [ ] No `border-2` on cards → `border` instead
- [ ] No `rounded-xl` / `rounded-[24px]` / `rounded-[32px]` on cards → `rounded-lg`
- [ ] No `font-mono` on body text
- [ ] No `text-[9px]` / `text-[10px]` on body text → `text-sm` minimum
- [ ] No `uppercase tracking-widest` on body text
- [ ] Inputs: `rounded border border-slate-200`
- [ ] Buttons: `rounded text-sm font-semibold`
- [ ] Back nav: text-only, no icon
- [ ] Status badges: `rounded-sm text-xs font-medium`
- [ ] Modal overlay: `bg-black/50` (not `bg-slate-950/80 backdrop-blur-md`)

### Task 6.2: Fix violations

Fix any violations found. Re-run tsc.

---

## Task Dependency Graph

```
Phase 0 (verify)
  |
Phase 1 (remove level/siswa) ──┐
  |                              |
Phase 2 (session detail) ───────┤
  |                              |
Phase 3 (blocked days UI) ──────┤  can run in parallel after Phase 0
  |                              |
Phase 4 (time-grid calendar) ───┤
  |                              |
Phase 5 (learner calendar) ─────┘  depends on Phase 4 component
  |
Phase 6 (design audit) ── runs after all phases
```

---

## Files Summary

| Phase | File | Action |
|-------|------|--------|
| 1 | `src/tentor/components/dashboard/Dashboard.tsx` | Delete level vars + totalSiswa KPI |
| 2 | `src/tentor/components/consultation/types.ts` | Add fields to StudentConsultation |
| 2 | `src/tentor/components/consultation/SessionDetailPage.tsx` | **CREATE** new component |
| 2 | `src/tentor/components/consultation/ConsultationSchedule.tsx` | Add detail page toggle |
| 2 | `src/tentor/components/consultation/ConsultationCard.tsx` | Add "Detail" button prop |
| 2 | `src/tentor/TentorApp.tsx` | Lift selectedConsultation state |
| 3 | `src/tentor/components/consultation/SetAvailabilityModal.tsx` | Add blocked-days section |
| 4 | `src/tentor/components/calendar/MentorCalendar.tsx` | Full rewrite (time-grid) |
| 5 | `src/learner/pages/mentoring/LearnerMentorCalendar.tsx` | **CREATE** new component |
| 5 | `src/learner/pages/mentoring/MentorDetail.tsx` | Embed calendar + click-to-fill |
| 6 | All above | Design compliance audit |
