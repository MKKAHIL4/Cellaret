# ADR 1: Technology stack

**Project:** Cellaret: Milestone 1

### Context
Cellaret must support account management, beverage lookup, personal collections and administrative workflows. A three-member team needs a maintainable architecture that can be delivered within the course milestones without unnecessary integration overhead.

### Decision
Use Django, Django templates, HTMX, HTML/CSS and PostgreSQL. Django owns business logic, validation, authentication and persistence; templates render full pages and HTMX requests HTML fragments for interactive operations. Use ordinary JavaScript where browser-only behavior is necessary.

### Alternatives and comparison
| Approach | Advantages | Trade-offs |
|---|---|---|
| Django + HTMX | One application, shared validation and session authentication, partial updates | Less suitable for complex client-side state |
| React + Django REST | Rich client interactions and reusable JSON API | Separate frontend build, API contracts and integration testing |
| Django templates alone | Few dependencies and simple deployment | More full-page reloads |
| React + managed backend | Rapid UI development with managed services | Still needs backend services, authorization and database design; provider dependency |

### Justification
Most collection workflows are forms, lists, searches and CRUD operations. Server-rendered HTML with targeted updates fits these workflows without maintaining a separate SPA and REST API. Django provides established form validation, ORM and authentication facilities. This reduces duplicated logic and allows team members to work on separate features within one application. The benefit depends on team familiarity and actual course requirements; React remains viable if rich client-side behavior is mandatory.

### Consequences and risks
- Benefits: simpler integration and deployment, reusable templates, consistent server-side validation.
- Costs: HTML fragment conventions must be agreed; highly interactive interfaces may need extra JavaScript.
- Mitigation: establish reusable templates, test full-page and partial responses, retain ordinary form submissions where practical, and keep CSRF protection enabled.

### Implementation and verification
1. Configure the selected stack and development environment; document dependencies and setup.
2. Create Django apps for accounts, catalogue and collections, with shared templates and static assets.
3. Implement one end-to-end collection workflow with HTMX and validate authentication, errors and accessibility.
4. Run automated Django tests and demonstrate the workflow on a shared environment.

### Acceptance criteria
The stack meets course requirements; a working vertical slice demonstrates authenticated collection CRUD and responsive partial updates.

