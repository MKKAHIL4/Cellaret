# SAQ API Research

**Project:** Cellaret | **Milestone:** 1 | **Scope:** Technical Analysis

## Objective
Investigate the SAQ catalogue GraphQL API for beverage discovery and collection management. The enhancement addresses instructor feedback that customers should not need to know a numeric SKU before searching.

## Previous research
The initial approach used `products(skus: [...])` to retrieve one or multiple known products. It returned identifiers, names, descriptions, images, attributes, availability and pricing. SKU lookup remains useful after a customer selects a product, but is not suitable as the primary discovery mechanism.

Postman was used for request experiments and automated response checks. Apollo Studio Explorer is the schema exploration tool requested by the instructor. Neither tool is required at application runtime.

## Dynamic keyword search
Use `productSearch` with a phrase supplied through GraphQL variables. The same operation can search whisky, vodka, wine or a brand without modifying the query text. Pagination parameters are also variables; the application may supply defaults rather than requiring the customer to enter them.

A previously captured whisky response reported 1,427 matches, 10 results per page and 143 pages. It also included a cocktail recipe, demonstrating that keyword matches are not necessarily purchasable beverages. Counts are historical observations, not current catalogue guarantees.

## Filtering and ranges
The accompanying query and variables files provide templates for the following scenarios. Server-side filters are candidates until their input types, attribute codes, indexed values and range boundaries are confirmed in Apollo Explorer and Postman.

| Scenario | Example | Validation status |
|---|---|---|
| Keyword | whisky, vodka | Keyword search reported working |
| Brand | Jack Daniel | Previously explored |
| Maximum price | whisky under CAD 40 | Attach verified response |
| Minimum price | whisky above CAD 50 | Attach verified response |
| Price range | CAD 25–50 | Attach verified response |
| Country | Canada | Confirm origin attribute and indexed value |
| Product type | vodka | Confirm type attribute and indexed value |
| Combined filters | Canadian whisky under CAD 40 | Attach verified response |
| Combined range | Canadian whisky CAD 30–60 | Attach verified response |
| Pagination | page 2, size 20 | Verify dynamic values |
| No matches | unlikely keyword | Verify empty result handling |

A keyword is not equivalent to a country or product-type filter. Inspect returned attributes and available facets/schema to identify the actual filterable fields. Do not assume a returned attribute is filterable. Verify whether ranges are inclusive; for strictly under CAD 40, enforce price < 40 when necessary. Confirm whether the indexed price corresponds to regular or final price.

If server-side filtering is unavailable, Django may filter normalized results locally. Filtering only one page is incomplete; bounded multi-page retrieval or a locally indexed catalogue is needed for broader coverage. Exclude recipes and non-beverage content using verified catalogue attributes rather than SKU format alone.

## Request configuration
Use the previously working SAQ endpoint and Magento/Adobe request headers from Postman. Store credentials and environment-specific values outside Git. Use Content-Type: application/json. In Postman Body → GraphQL, paste one operation and its matching variables object. Use Apollo Explorer to verify the schema and supported filter syntax.

## Automated validation
Check HTTP status, absence of GraphQL errors, response structure, product identifiers, numeric prices and currency. For filtered tests, check every returned beverage against the requested criteria and distinguish empty results from successful non-empty matches. Verify pagination metadata, missing optional fields and API failures. A 200 response alone is not proof of GraphQL success.

## Evidence to add
Place sanitized PNG screenshots and JSON responses in `evidence/`. Suggested filenames:

- SAQ-Generic-Search.png / SAQ-Generic-Search.json
- SAQ-Price-Filter.png / SAQ-Price-Filter.json
- SAQ-Country-Filter.png / SAQ-Country-Filter.json
- SAQ-Combined-Filters.png / SAQ-Combined-Filters.json
- SAQ-Price-Range.png / SAQ-Price-Range.json
- SAQ-Generic-Test-Results.png

Retain existing SKU lookup evidence and test scripts. Record actual filter codes, variables, response counts and test outcomes after validation. Remove credentials, cookies and tokens from screenshots and exports.

## Application integration
Django will receive validated search parameters from the frontend, call the SAQ API, normalize responses and render results. Selected beverages can be persisted in PostgreSQL through the Django ORM. See [SAQ_Django_Integration.md](SAQ_Django_Integration.md).

## Conclusion
Keyword search removes the need for customers to know SKUs. Optional filters and ranges are the next enhancement, subject to verified API support. This research does not establish a completed production integration or successful execution of every proposed filter.
