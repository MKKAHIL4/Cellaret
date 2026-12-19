# Milestone 2 Package — Handoff Notes

## Included
- The Django project supplied in the original ZIP, preserving its existing apps, migrations, documentation, and source files.
- The latest approved bilingual Cellaret homepage preview, copied unchanged to `docs/design/APPROVED_MILESTONE_2_HOMEPAGE_PREVIEW.html`.
- `.env.example` for local configuration.

## Important architecture check
The project currently uses Django templates, HTML, CSS, and JavaScript. The Milestone 2 assignment text previously reviewed specifies that React connects to Django. These are different architectures. This package preserves the Django-only direction previously selected in the conversation; it does **not** claim that the React requirement has been satisfied or that the teacher approved replacing React.

Before submitting, confirm with the teacher whether Django templates are accepted instead of React. If React is mandatory, the frontend must be implemented accordingly while retaining Django as the backend.

## Current implementation status
This is a clean, portable project handoff based on the supplied project, not a claim that every Milestone 2 feature is complete or tested. The supplied source currently contains the Django accounts, catalogue, and cellar apps and SAQ research materials. Some application workflows and styling files still require implementation and verification.

## Setup
1. Install and start PostgreSQL.
2. Copy `.env.example` to `.env` and enter your local database credentials.
3. From this folder, run:

   `uv sync`

   `uv run python manage.py migrate`

   `uv run python manage.py createsuperuser`

   `uv run python manage.py runserver`

4. Open `http://127.0.0.1:8000/`.

Do not commit `.env`. It is intentionally excluded from this package.
