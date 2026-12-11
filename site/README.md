# Project Phoenix demo

A clickable demo of EduChange's Project Phoenix: a self-paced learning space attached to a student's own class.
It shows one maths class (10B, quadratic equations) from two sides:

- **Emma (student):** weekly XP goal, topic progress, video lessons with the teacher's notes, a study assistant that answers only from the teacher's material, adaptive practice, and private 1-on-1 requests.
- **Ms Laura (teacher):** knowledge-gap alerts, a class heat map, AI-drafted questions to approve, material upload, and a 1-on-1 inbox.

Actions in one view show up in the other. Open both views in two tabs during a demo.

## Run locally

```bash
cd site
npm install
npm run dev      # http://localhost:5173
npm test         # unit tests for the adaptive practice logic
npm run build    # type-check and build to site/dist
```

## How it is built

- Vite, React and TypeScript. Hash routing (`#/student`), because GitHub Pages only serves static files.
- No backend. Demo state is kept in the browser's `localStorage`; use **Reset demo** in the sidebar to start over.
- The assistant is scripted (`src/data/assistant.ts`) so the demo never fails live. In the real product this would be an LLM retrieving from the teacher's uploaded material, called through a server so the API key is never exposed.
- Lesson videos are real YouTube videos by The Organic Chemistry Tutor, embedded through `youtube-nocookie.com` (YouTube's privacy-enhanced mode). Video IDs are in `src/data/course.ts`.
- Fonts (Unbounded, Atkinson Hyperlegible) are bundled, so the only third-party requests come from the YouTube embeds.
- All names and numbers are invented demo data.

## Deploy

Pushing changes under `site/` to `main` runs `.github/workflows/deploy-site.yml`, which tests, builds and publishes `site/dist` to GitHub Pages.
In the repository settings, set **Pages → Source** to **GitHub Actions** once.

Phoenix logo: Pngtree.
