# SAQ API research and feasibility

## Objective and method
Use Postman to assess whether the SAQ catalogue can supply product metadata for Cellaret. The supplied JSON confirms a successful GraphQL product lookup for SKU 11582907. This is evidence of technical feasibility, not a guarantee of a public or supported integration contract.

## Request configuration
- Method: POST; endpoint used in the earlier project workflow: `https://catalog-service.adobe.io/graphql` (confirm against the working Postman request before reproduction).
- Body: GraphQL; see [query](evidence/SAQ-Product-Query.graphql).
- Use the existing working headers in Postman. Exact header values were not supplied in the response evidence. Do not commit credentials, cookies, tokens or private environment exports.
- Send the request and inspect JSON for `data.products` and any `errors`. Run the [proposed tests](evidence/SAQ-Postman-Tests.js) in Scripts → Post-response. HTTP status and automated test results are not established by the JSON alone.

## Observed result and mapping
| JSON path / attribute name | Database field | Observed value |
|---|---|---|
| `sku` | `saq_code` | 11582907 |
| `name` | `name` | Jack Daniel's Old No 7 |
| `identite_produit` | `liquor_type` | Whiskey américain |
| `price.final.amount.value` | `price` | 55.0 |
| `price.final.amount.currency` | `currency` | CAD |
| `pourcentage_alcool_par_volume` | `alcohol_percentage` | 40.000000 |
| `format_contenant_ml` | `volume_ml` | 1140 |
| `pays_origine` | `country` | États-Unis |
| `region_origine` | `region` | Tennessee |
| `nom_producteur` | `producer` | Jack Daniel Distillery |
| `couleur` | `color` | Ambré(e) |
| `pastille_gout` | `taste_profile` | Mi-corsé et boisé |
| `argumentaire_vente_externe` | `description` | Nonempty HTML marketing text |
| `images[0].url` | `image_url` | HTTPS bottle image URL |
| `url` | `product_url` | https://www.saq.com/fr/11582907 |
| `inStock` | `in_stock` | False |

The top-level description fields are empty; the marketing attribute contains HTML. Stock false does not establish availability at every store. The returned price is a captured value, not a current price guarantee. Attribute values may be strings or arrays. The [captured JSON](evidence/SAQ-Product-Response.json) preserves the product payload; the request identifier was removed.

## Proposed integration
Frontend → Django endpoint → SAQ GraphQL adapter → validation and mapping → PostgreSQL → frontend. Look up by SKU, normalize attributes by name, convert numeric strings to decimal/integer, sanitize HTML or extract plain text, validate image URLs, and upsert by unique SAQ code. Preserve user collection data separately. Use a timeout, bounded retries for transient failures, and a cache/refresh policy; manual entry remains available if lookup fails. Do not overwrite valid values with missing data without an explicit policy.

## Risks and validation plan
| Risk | Mitigation / next test |
|---|---|
| Access terms, image rights, rate limits unknown | Confirm permission and applicable terms before deployment or public redistribution; avoid bulk scraping |
| Endpoint or schema changes | Isolate adapter; test missing attributes and GraphQL errors |
| Missing product or network failure | Test invalid SKU, empty results, timeout and manual fallback |
| Stale price or stock | Record sync timestamp and label catalogue data appropriately |
| Unsafe HTML or URLs | Sanitize content; restrict outbound requests and image handling |
| One product only | Test different categories, missing values, and multiple SKUs |

## References for implementation (not independently rechecked in this deliverable)
- [Adobe Catalog Service products query](https://developer.adobe.com/commerce/webapi/graphql/schema/catalog-service/queries/products)
- [SAQ product page](https://www.saq.com/fr/11582907)
- Primary evidence: supplied Postman JSON response.
