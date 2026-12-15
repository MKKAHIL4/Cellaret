# Cellaret – Milestone 1 Technical Analysis

This directory documents architecture decisions, database design and SAQ API research for Cellaret.

## Deliverables

| File or directory | Purpose |
|---|---|
| [ADRs/](ADRs/) | Architecture decision records |
| [ERD.md](ERD.md) | Entity relationship model |
| [SAQ_API_Research.md](SAQ_API_Research.md) | SKU lookup, dynamic search and filter research |
| [SAQ_Generic_Queries.graphql](SAQ_Generic_Queries.graphql) | Reusable keyword and candidate filter operations |
| [SAQ_GraphQL_Variables.json](SAQ_GraphQL_Variables.json) | Search scenarios and variables |
| [SAQ_Django_Integration.md](SAQ_Django_Integration.md) | Proposed frontend, backend and database integration |
| [evidence/](evidence/) | Existing and additional Postman evidence and ERD |

## Generic GraphQL search and filtering enhancement
Following instructor feedback, the research moves from known-SKU lookup to customer-driven keyword discovery. It includes dynamic pagination and candidate filters for product type, country, minimum/maximum price and combined criteria. SKU lookup remains useful for retrieving a selected product.

## Reproduce the research
1. Open the previously configured SAQ request in Postman or Apollo Studio Explorer.
2. Verify the endpoint schema and configure the required headers securely.
3. Copy one operation from the GraphQL file into Body → GraphQL.
4. Copy only the matching scenario's `variables` object from the JSON file into the variables panel.
5. For filtered operations, verify input types, replace placeholder attribute codes and confirm indexed values and range semantics.
6. Execute the request and check both HTTP status and GraphQL response errors. Validate returned products against the criteria.
7. Save sanitized screenshots and JSON results in `evidence/` and update the research validation table.

## Status and limitations
Keyword search has been reported working in Postman. The supplied filter templates and Django examples require live verification; they are not evidence of completed integration. Retain existing technical analysis files and evidence. Update ADR3 if the team adopts the new integration decision. Do not commit API credentials or sensitive environment exports.
