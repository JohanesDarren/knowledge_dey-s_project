---
name: aisemut-posting-workflow
description: How AISemut social posts are scheduled via OpenPost MCP and how the KONTEN SIAP POST folder is organized; user wants no confirmation for clear posting orders
metadata:
  node_type: memory
  type: feedback
  originSessionId: b2e4217f-c5f8-4953-954c-39808744ad7e
  modified: 2026-12-03T22:09:38.183Z
---

User said (2026-12-04): no need to ask permission before acting when the order is clear (schedule, publish, move files in OpenPost / KONTEN SIAP POST).

**Why:** user gives explicit commands and finds confirmation prompts redundant.
**How to apply:** for AISemut content work, execute directly, then report.

Workflow facts:
- Folder `16. AISEMUT/KONTEN SIAP POST/`: new videos in root → schedule → move to `SCHEDULED/`; once published → `POSTED/`. Log + all captions in `SCHEDULED/jadwal.md` (numbered #1..., keep updating).
- OpenPost MCP (`openpost`, https://post.aisemut.org/mcp), workspace "Aisemut". Each post = IG reel + Threads video (topic_tag: AI/Creator/Tech/Business Threads) + YouTube short (category 27, public). Slots 12:00 WIB (05:00Z) & 19:00 WIB (12:00Z).
- Caption style: IG with emoji list + "Bareng @kolabfit @jagoai_ @kroombox" + hashtags starting #aisemut; Threads plain + closing question; YT title ends "#Shorts".
- User uploads new videos to OpenPost Media first; use list_media to find IDs.
- Known issues: Threads often fails (ambiguous provider write); YouTube needed reconnect as of 2026-12-04 (YT drafts #14–#21 saved separately, titled "(YouTube - tunggu reconnect)").
