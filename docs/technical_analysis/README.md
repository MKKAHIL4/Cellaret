# Cellaret - Technical Analysis

**Milestone 1 -- Status: preliminary design**

## Objective
Assess the feasibility of a beverage collection application that supports manual entry and SAQ catalogue lookup, personal collections and three account roles.

| Deliverable | Status |
|---|---|
| [ERD and data dictionary](ERD.md) | Proposed logical design; editable Word copy included |
| [SAQ API research](SAQ-API-Research.md) | One detailed product response verified from supplied Postman evidence |
| [Architecture decisions](ADRs/README.md) | Proposed; team approval pending |

## Evidence and next steps
- [Editable Word ERD](evidence/Cellaret-ERD.docx)
- [Captured SAQ response](evidence/SAQ-Product-Response.json) (request identifier removed)
- [Postman query](evidence/SAQ-Product-Query.graphql) and [test script](evidence/SAQ-Postman-Tests.js)

Next: confirm stack and permissions with the team, verify catalogue access terms and credentials, run the automated tests, test multiple products and failures, then implement Django models, migrations and the API adapter. No deployed application, payment integration or database migration is claimed.
