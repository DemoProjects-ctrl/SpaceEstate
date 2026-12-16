# SpaceEstate

SpaceEstate is an India-first, free-to-use 3D real estate marketplace and project studio. It is an original implementation, with a distinct architecture-inspired interface and original demonstrator assets. It does not copy or use proprietary assets from the reference websites.

## Features

- Responsive public property search; apartment, villa, plot, gated community, township and commercial concept projects.
- Property detail, filters, saved items, up to four-way comparison, map links, inventory and availability.
- Real client-side WebGL geometry with orbit, aerial, first-person and guided camera modes; selectable plots and floors, environmental lighting and measurement tools; isolated/exploded floors, illustrated interior customization and 360° image navigation.
- Developer sign-up with email verification, private supporting-document submission, manual admin approval, project/asset authoring, units/pricing, enquiry and visit dashboard and inventory/lead analytics.
- GLB exterior and interior model upload (including Draco and Meshopt compression and KTX2 textures), plan and equirectangular panorama upload, and a drag-to-draw 2D layout editor with linked units and automatically generated conceptual 3D blockouts.
- Authenticated administration, seller approval, listing moderation, authenticated private document access and public-only approved listing assets.
- PostgreSQL-backed storage, local persistent fallback for development, email delivery via SMTP, Docker and Railway configuration.
- Light/dark themes and translated primary UI labels in English, Telugu and Hindi.

## Project structure

- src/main.jsx — marketplace, explorer UI, developer and admin portals
- src/Scene.jsx — Three.js scene geometry, materials, camera controls and model loaders
- src/styles.css — responsive interface and themes
- src/locales.js — interface labels
- server/index.js — REST API, authorization, persistence and file access
- public/projects.json — six illustrative demo projects
- public/images and public/models — original render and reusable compressed room model
- scripts — Blender source generation, decoder preparation and browser checks

## Local use

Node.js 24+ recommended:

```sh
npm ci
cp .env.example .env
# Choose your own long JWT_SECRET and admin credentials. Use real SMTP for email.
npm run build
npm start
```

The server serves the complete app at http://localhost:8080. For frontend dev, run npm start and npm run dev separately. The Vite dev proxy routes API calls to port 8080.

If DATABASE_URL is unset, a persistent JSON data store is used for local development; set a PostgreSQL connection string for production. Do not use the JSON fallback for a high-concurrency deployment.

Set DEV_SHOW_CODES=true only in a non-production test environment to see simulated verification codes. Do not enable it in production. Production email verification and enquiry/visit notifications require SMTP_HOST, SMTP_PORT, SMTP_USER, SMTP_PASS and MAIL_FROM. When not configured, the API accurately reports that email cannot be delivered.

## Railway deployment

1. Connect the GitHub repository to a new Railway service. Railway uses the included Dockerfile.
2. Provision a PostgreSQL service and set DATABASE_URL to its connection reference.
3. Set JWT_SECRET to a unique high-entropy random secret. Set ADMIN_EMAIL and ADMIN_PASSWORD (at least 12 characters, unique). The admin is bootstrapped only if the email does not already exist. Never commit secrets.
4. Attach a persistent volume to /app/uploads and set UPLOAD_DIR=/app/uploads. Use a separate or persistent DATA_DIR only if running the development JSON fallback (not recommended in production).
5. Configure SMTP credentials and MAIL_FROM for real email verification and notifications. Set PUBLIC_URL to the site's actual URL.
6. Generate a Railway domain. Health check: /api/health. The value returned by database should be postgresql, and emailConfigured should be true before a production launch.

Actual developer documents and assets must be supplied by their authorized owners. Only approved listings are public. The service does not process payments.

## Quality and limitations

- The included 3D demo projects and 360° room rendering are original **concept visualization**, not photographs, official real estate plans or purchasable properties. The architectural model quality is illustrative, not equivalent to high-end Unreal Engine production scans. The browser can display professional GLB models imported by an authorized developer.
- Measurements in the procedural demo and generated layout blockout are conceptual geometry units; use authoritative surveyed drawings for real dimensions. The drag-and-drop editor creates blockouts, not engineering-grade CAD/BIM.
- Imported model floor separation requires named Floor_01 / Level_1 nodes. Imported models retain authored materials; customization controls are designed for the built-in concept interiors. Actual listing interiors and panoramas require the corresponding individual uploaded assets; they are not substituted with a fictional room.
- True first-person navigation is free movement; it is not a complete collision/physics simulation, and hardware rendering performance varies. Professional browser-friendly assets should use optimized geometry and textures.
- Telugu and Hindi translate primary UI labels; some technical workflow/help text and user-authored listing content remains English.
- Manual moderation and security controls are implemented, but the system has not undergone independent penetration, regulatory, accessibility or load testing. Adjust privacy/terms, admin onboarding and data retention policies before handling real users and verification documents.
- The public demo inventory is simulated and expressly cannot generate actual enquiries or bookings.

## Tests

```sh
npm test
npm run build
# Start the app with test-only credentials, then run:
npm run test:ui
```

The REST integration test creates isolated temporary storage and tests registration, verification, authorization, document privacy, model upload, publication, enquiries, visits, favorites and persistence after restart. UI tests require a Chromium-compatible environment and test marketplace controls, WebGL rendering, navigation, comparison, themes and a mobile viewport.

## Original assets

The concept geometry, cover renderings and panorama were made for SpaceEstate with generated Three.js geometry and Blender source scripts. GLB sample import is included. Three.js and other dependencies are separately licensed under their respective open-source terms.

## Real aerial terrain reference

Open **Real terrain** in the header, or visit `/#kadiri-terrain` directly. This separate reference viewer uses original drone imagery of fields near Kadiri/Oravoy (former Anantapur district, now Sri Sathya Sai district), captured on 11 January 2023, and Copernicus GLO-30 elevation data. It provides orbit, aerial, low-angle, fly-around, original-photo, approximate horizontal-distance and relief controls. The displayed crop represents about 194 × 166 metres of landscape; it does not represent a legal property boundary or a real listing. See LICENSE-ASSETS.md and the viewer's source notice for imagery and elevation licences. Elevation is resampled from a 30 m digital surface model; trees and structures are visible in the orthophoto, not individually reconstructed.

Run `node scripts/terrain-test.mjs` with a local server on port 8091, or set TEST_BASE_URL to the intended deployment URL.

## Cinematic property exploration

From the homepage, select **Start cinematic tour** (or open `/#cinematic/se-orchard`). The live WebGL experience opens with an aerial camera journey and supports orbit, aerial and selected-space fly-in views. Hover over a highlighted unit, or tap on touch screens, to preview its dimensions, availability and price. The accessible inventory list provides the same choices without a precision pointer. Available spaces open a property card; reserved/sold spaces cannot be selected. The card supports project shortlisting, and, for public actual listings with linked editor geometry, enquiries and site visits. Return to the overview or open the original advanced 3D viewer at any point. The Kadiri plot study uses the licensed real aerial imagery and terrain as a base for **illustrative** plots. Other demo buildings remain original architectural concept models. Imported professional models without authored unit-to-geometry links use the advanced viewer rather than simulated spatial hotspots. Camera journeys are generated interactively rather than prerecorded movies; reduced-motion settings are respected.

Run `node scripts/cinematic-test.mjs` with the app on port 8092 (or specify TEST_BASE_URL) to verify the cinematic navigation, selection, unavailable guard, shortlist, deep link and mobile layout.
