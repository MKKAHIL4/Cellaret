# ADR-003: SAQ catalogue integration

### Context
Cellaret can reduce manual entry by retrieving beverage metadata from the SAQ catalogue. The external service is not under the team's control and its long-term access conditions are not established.

### Decision
Use a server-side Django adapter for GraphQL SKU lookup, response validation, field mapping and local persistence. Provide manual entry when a product cannot be retrieved. Cache or reuse catalogue records only where permitted by applicable access and data-use terms.

### Alternatives and comparison
| Approach | Advantages | Trade-offs |
|---|---|---|
| Server-side adapter | Central validation, controlled configuration and error handling | Requires adapter maintenance |
| Direct browser calls | Fewer backend steps | Exposes request configuration and may encounter cross-origin restrictions |
| Manual entry only | No external dependency | More user effort and inconsistent metadata |

### Evidence and justification
The Postman experiment against `https://catalog-service.adobe.io/graphql` retrieved SKU `11582907` (Jack Daniel's Old No 7). The observed screenshot reports HTTP 200 OK, 10/10 tests passed and 49 ms response time. The response includes CAD 55.00, 40% alcohol, 1140 ml and an HTTPS image URL. This establishes feasibility for one lookup, not guaranteed availability, permission, rate limits or production performance.

| GraphQL response | BEVERAGE field |
|---|---|
| sku | saq_code |
| name | name |
| price.final.amount.value / currency | price / currency |
| attributes.identite_produit | liquor_type |
| attributes.pourcentage_alcool_par_volume | alcohol_percentage |
| attributes.format_contenant_ml | volume_ml |
| attributes.pays_origine / region_origine / nom_producteur | country / region / producer |
| attributes.couleur / pastille_gout | color / taste_profile |
| attributes.argumentaire_vente_externe | description (sanitize HTML) |
| images[0].url / url / inStock | image_url / product_url / in_stock |

The adapter converts numeric strings, handles missing optional fields and assigns local category, source and synchronization timestamp. The API's stock flag is not the user's collection quantity.

### Consequences and risks
- Benefits: less manual entry, consistent mapping and reusable catalogue records.
- Costs: external dependency, changing schema, stale prices and possible access restrictions.
- Mitigation: verify authorization and terms before deployment; use timeouts, bounded retries for transient failures, rate controls, safe logging, and manual fallback. Keep sensitive configuration server-side. Do not overwrite personal purchase data during catalogue refresh.

### Implementation and verification
1. Reproduce the Postman query and retain the successful test evidence.
2. Implement the adapter and unit tests using saved response fixtures.
3. Handle HTTP failures, GraphQL errors even with HTTP 200, missing SKU, null fields and malformed numeric values.
4. Validate and upsert catalogue records by SAQ code; preserve local collection data.
5. Confirm permitted usage before enabling live integration.

### Acceptance criteria
The tested SKU maps correctly; failure paths are handled without data loss; manual entry works; external access conditions are confirmed before production use.

### Evidence
- [API research](../SAQ-API-Research.md)
- [GraphQL query](../evidence/SAQ-Product-Query.graphql)
- [JSON response](../evidence/SAQ-Product-Response.json)
- [Postman tests](../evidence/SAQ-Postman-Tests.js)
- [Test results screenshot](../evidence/SAQ-Postman-Test-Results.png)

