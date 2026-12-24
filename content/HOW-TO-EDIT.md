# How to edit the Mission Map (for Dhaval and the team)

Everything learners see in the map lives in one file: [`content/mission-map.yaml`](mission-map.yaml).
To read it like a document, open [`CONTENT-PACK.md`](CONTENT-PACK.md). It is rebuilt from the YAML every time you save.

## Change something in 4 steps

1. Open `content/mission-map.yaml` on GitHub and click the pencil icon (Edit).
2. Change the text, a link, the hours or a video chapter. Copy an existing entry when you add a new one.
3. Click **Commit changes** and commit straight to `main`.
4. Wait about a minute. GitHub checks the file and publishes it. Every learner who taps **Sync with GitHub** gets your change.

If something is wrong (a missing link, a bad timestamp, broken indentation), the check fails, GitHub emails you the exact line to fix, and learners keep the last good version.

## What you can change

| You want to | Edit this |
|---|---|
| Change a video, playlist or doc link | `blocks` → the block → `links` |
| Say which parts of a video to skip | `chapters`: `at`, `title`, `skip_if` (1 basic, 2 intermediate, 3 expert, 0 everyone skips it because another block covers it) |
| Add or remove a learning block | Copy a block, give it a new `id`, set `phase` (0 to 7, see `phases`) and `hours` |
| Change hours | `hours` (beginner level; Customize shortens it for people who know the skill) |
| Change a mission | `missions` → `M1` to `M4`: title, scenario, build steps, interview questions |
| Change the Learn / Do / Show / Approach text | `steps` |
| Change the cohort box | `cohort` (title, points, date note, waitlist link) |
| Add or remove a career guidance Short | `shorts` → `items`: the YouTube id (after /shorts/ in the link) and a title. Newest first |
| Show a block as an Approach task (LinkedIn, networking) | add `step: approach` to the block |
| Give a block only to some learners | `for_stages`: any of student, fresher, tech, data, nontech, break. Everyone else sees it in Go deeper |
| Change the weekly DSA track | `dsa_track`: the Customize question, `options` (hours per week for each target), `patterns` (one per week), links and prompt |
| Add the tutorial video when it is live | `tutorial`: set `video_id` (11 characters after watch?v=) and commit. The video then appears beside the steps, also for learners who already have the page. `chapters` are optional and replace the steps |
| Link a job skill to where it is taught | `skill_map`: job skill name → block `id`, mission (`M1` to `M4`), or plain text |

## Keep in sync with the courses

Each block's `why` line says which **live cohort** session it matches. When the cohort or Bootcamp 4.0 changes, update the matching block here.

## The job pulse

`data/job-pulse.json` is rebuilt every Monday from the latest ~1,000 data engineer job posts worldwide (LinkedIn, Naukri, Indeed, Glassdoor). You do not edit it. If a new skill keeps showing up, add a block for it and map it in `skill_map`.
