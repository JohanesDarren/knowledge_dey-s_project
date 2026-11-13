# Tentor Mentoring — Real Data + Blocked Time Ranges Fix

> Branch: afdikk | No commits without permission

## Problem Summary

The tentor mentoring tab shows hardcoded dummy data everywhere:
- Star rating: literal `"4.98 ★"` string, not from DB
- Satisfaction count: `completedCount + 12` (fabricated)
- Honorarium: always `200000` fallback when DB price is null
- Student badge: always `'LEARNER'` hardcoded
- Student avatar: always `picsum.photos` placeholder, ignores DB `avatar`
- Learner calendar mapping is broken — API returns `blockedDates` but code reads `blockedDays`

Plus: tentor should block TIME RANGES (e.g. 9AM-12PM Monday) not just full days. Currently `mentor_blocked_days` table blocks full dates only.

---

## Phase 1: Fix Dummy Data in Mentoring Tab

### 1.1: Fix ConsultationMetrics — hardcoded star rating

**File:** `src/tentor/components/consultation/ConsultationMetrics.tsx`

**Current (lines 68, 71):**
```tsx
4.98 ★
{completedCount + 12}
```

**Fix:** Add `avgRating` and `totalReviewCount` props. Compute from consultations data.

New props:
```tsx
avgRating: number;        // real avg from DB studentRatings
totalReviewCount: number;  // real count of rated consultations
```

Render: `{avgRating.toFixed(1)} ★` and `{totalReviewCount} ulasan`

### 1.2: Compute real rating in ConsultationSchedule

**File:** `src/tentor/components/consultation/ConsultationSchedule.tsx`

After `fetchConsultations()` maps data, add:
```ts
const ratedConsultations = consultations.filter(c => c.studentRating?.stars);
const avgRating = ratedConsultations.length > 0
  ? ratedConsultations.reduce((s, c) => s + (c.studentRating?.stars || 0), 0) / ratedConsultations.length
  : 0;
const totalReviewCount = ratedConsultations.length;
```

Pass to `<ConsultationMetrics avgRating={avgRating} totalReviewCount={totalReviewCount} ...>`

### 1.3: Fix honorarium fallback — use DB sessionFee

**File:** `src/tentor/components/consultation/ConsultationSchedule.tsx` (line 83, 89)

Change:
```ts
honorarium: item.price ? parseInt(item.price.replace(/[^0-9]/g, '')) : 200000,
```
to:
```ts
honorarium: item.price ? parseInt(String(item.price).replace(/[^0-9]/g, '')) : (item.sessionFee || 0),
```

### 1.4: Fix student badge — use DB data

The DB `users` table may have role/badge info. If not, derive from consultation count.
For now: if `item.studentBadge` exists in DB, use it; otherwise show nothing (no badge) instead of fake "LEARNER".

**File:** `src/tentor/components/consultation/ConsultationSchedule.tsx` (line 77)

Change:
```ts
studentBadge: 'LEARNER',
```
to:
```ts
studentBadge: item.studentBadge || '',
```
Also update `ConsultationCard.tsx` to hide badge span when empty.

### 1.5: Fix student avatar — use DB avatar

**File:** `ConsultationSchedule.tsx` (line 76)

Change:
```ts
studentAvatar: item.avatar || 'https://picsum.photos/seed/useravatar/150/150',
```
to:
```ts
studentAvatar: item.avatar || '',
```
And update card to show initials fallback when no avatar.

### 1.6: Verify tsc

---

## Phase 2: Fix Learner Calendar — Broken Mapping

### 2.1: Fix API response mapping

**File:** `src/learner/pages/mentoring/LearnerMentorCalendar.tsx`

The `/api/mentors/:id/calendar` returns:
```json
{ "slots": [...], "bookedDates": [...], "blockedDates": [...], "month": "..." }
```

But code reads:
```ts
const blocked = (calendarData as any)?.blockedDays || (calendarData as any)?.blocked || [];
```

**Fix:** Change to:
```ts
const blocked: BlockedDay[] = ((calendarData as any)?.blockedDates || []).map((b: any) => ({
  id: b.date,
  blockDate: b.date,
  reason: b.reason || '',
}));
```

Also use `bookedDates` to mark booked slots differently (currently only shows green available + red blocked, but booked slots are not differentiated).

### 2.2: Mark booked vs available vs blocked

- Available: green `bg-emerald-50 border-emerald-200`
- Booked: blue/gray `bg-slate-100 border-slate-200` (not clickable, show "Dipesan")
- Blocked: red `bg-red-50 border-red-100`

### 2.3: Verify tsc

---

## Phase 3: Blocked Time Ranges (Backend + Frontend)

### 3.1: Add time-range fields to mentor_blocked_days

**DB migration** (SQL):
```sql
ALTER TABLE mentor_blocked_days ADD COLUMN IF NOT EXISTS blockStart TIME;
ALTER TABLE mentor_blocked_days ADD COLUMN IF NOT EXISTS blockEnd TIME;
```

If `blockStart` is null → full day blocked (backward compat).
If `blockStart` is set → only that time range is blocked on that date.

### 3.2: Update POST endpoint to accept time range

**File:** `server/routes/mentoring.routes.ts` — POST `/api/tentor/blocked-days`

Accept new optional fields: `blockStart`, `blockEnd` in request body.

Insert:
```ts
await pool.query(
  'INSERT INTO mentor_blocked_days (id, mentorId, mentorName, blockDate, blockStart, blockEnd, reason) VALUES (?,?,?,?,?,?,?)',
  [id, userId, mentorName, blockDate, blockStart || null, blockEnd || null, reason || null]
);
```

### 3.3: Update GET endpoint to include time range

Return `blockStart` and `blockEnd` in the response.

### 3.4: Update SetAvailabilityModal blocked-days form

**File:** `src/tentor/components/consultation/SetAvailabilityModal.tsx`

Add time-range inputs to the "Blokir Hari" section:
- Date picker (existing)
- Start time + End time inputs (new, optional)
  - If both empty → full day blocked (existing behavior)
  - If set → only that range blocked
- Reason (existing)

Display blocked items with time range when present:
```
12 Agu 2026 — 09:00-12:00 — Cuti
13 Agu 2026 — (sepanjang hari) — Libur
```

### 3.5: Update MentorCalendar to respect time-range blocks

**File:** `src/tentor/components/calendar/MentorCalendar.tsx`

Current behavior: if a date is blocked, the entire day is shown as red.
New behavior: if `blockStart` and `blockEnd` are set, only those specific hours are blocked — show individual cells as red, other hours are available.

Implementation: Instead of `getBlockedForDate()` returning one blocked entry, check per-hour:
```ts
const isHourBlocked = (date: Date, hour: number): BlockedDay | undefined => {
  return blockedDays.find(bd => {
    const bdDate = new Date(bd.blockDate);
    if (bdDate.toDateString() !== date.toDateString()) return false;
    if (!bd.blockStart) return true; // full day
    const startH = parseInt(bd.blockStart.split(':')[0]);
    const endH = parseInt(bd.blockEnd.split(':')[0]);
    return hour >= startH && hour < endH;
  });
};
```

### 3.6: Update LearnerMentorCalendar similarly

Same per-hour blocking logic.

### 3.7: Verify tsc

---

## Phase 4: Calendar Range 8AM-6PM

### 4.1: Update both calendars

**Files:**
- `src/tentor/components/calendar/MentorCalendar.tsx`
- `src/learner/pages/mentoring/LearnerMentorCalendar.tsx`

Change:
```ts
const HOURS = Array.from({ length: 14 }, (_, i) => i + 8); // 8-21
```
to:
```ts
const HOURS = Array.from({ length: 11 }, (_, i) => i + 8); // 8-18 (8AM-6PM)
```

---

## Phase 5: Full Integration Check

- Load tentor mentoring tab → verify metrics show real data (not 4.98 fake)
- Load calendar tab → verify 8AM-6PM range, blocked time ranges show correctly
- Add blocked time range (e.g. Monday Aug 10, 9AM-12PM) → verify red cells only on those hours
- Load learner mentor detail page → calendar shows available/booked/blocked correctly
- Click available slot → pre-fills form correctly

---

## Files Modified

| Phase | File | Action |
|-------|------|--------|
| 1.1 | `ConsultationMetrics.tsx` | Add avgRating/totalReviewCount props, remove hardcoded 4.98 |
| 1.2 | `ConsultationSchedule.tsx` | Compute real rating from consultations, pass to metrics |
| 1.3 | `ConsultationSchedule.tsx` | Fix honorarium fallback |
| 1.4 | `ConsultationSchedule.tsx` + `ConsultationCard.tsx` | Fix badge to use DB data |
| 1.5 | `ConsultationSchedule.tsx` + `ConsultationCard.tsx` | Fix avatar to use DB data |
| 2.1 | `LearnerMentorCalendar.tsx` | Fix `blockedDates` mapping |
| 2.2 | `LearnerMentorCalendar.tsx` | Add booked slot visualization |
| 3.1 | DB migration | ALTER TABLE mentor_blocked_days |
| 3.2 | `mentoring.routes.ts` | POST endpoint — accept time range |
| 3.3 | `mentoring.routes.ts` | GET endpoint — return time range |
| 3.4 | `SetAvailabilityModal.tsx` | Add time-range inputs to blocked-days form |
| 3.5 | `MentorCalendar.tsx` | Per-hour blocked checking |
| 3.6 | `LearnerMentorCalendar.tsx` | Per-hour blocked checking |
| 4.1 | `MentorCalendar.tsx` + `LearnerMentorCalendar.tsx` | 8AM-6PM range |

---

## Dependencies

```
Phase 1 (dummy data) ── no deps, runs standalone
Phase 2 (learner calendar fix) ── no deps, runs standalone
Phase 3 (blocked time ranges) ── 3.1 → 3.2/3.3 → 3.4/3.5/3.6 (backend first, then frontend)
Phase 4 (calendar range) ── no deps, runs anytime
Phase 5 (integration) ── after all phases
```
