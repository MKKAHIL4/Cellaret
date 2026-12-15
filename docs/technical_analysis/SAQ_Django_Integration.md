# SAQ Django Integration

**Project:** Cellaret | **Milestone:** 1 | **Status:** Proposed implementation

## Architecture
The proposed Django + HTMX frontend approach uses Django views and templates, a server-side SAQ service and PostgreSQL. Confirm the final frontend choice with the team; the service design also supports React.

```mermaid
flowchart TD
 A[Customer search form] --> B[Django view and validation]
 B --> C[SAQ service]
 C --> D[SAQ GraphQL API]
 D --> E[Normalize beverage results]
 E --> F[HTML partial returned to HTMX]
 E --> G[Save selected beverage]
 G --> H[PostgreSQL via Django ORM]
```

## Search without database storage
The customer enters a keyword and optional filters. HTMX sends the parameters to a Django GET view. Django validates the values, builds GraphQL variables, calls the SAQ endpoint and renders a results partial. No permanent database write is required for browsing.

Example form (proposed):

```html
<form hx-get="/beverages/search/" hx-target="#results">
  <input name="q" placeholder="Search beverages">
  <input name="country" placeholder="Country">
  <input name="min_price" type="number" min="0" step="0.01">
  <input name="max_price" type="number" min="0" step="0.01">
  <button type="submit">Search</button>
</form>
<div id="results"></div>
```

## Backend service example
Keep the endpoint and previously verified headers in Django settings populated from environment variables. The following illustrative function accepts one GraphQL operation and its variables; it has not been executed against SAQ.

```python
import requests
from django.conf import settings


def search_saq(query, variables):
    response = requests.post(
        settings.SAQ_GRAPHQL_URL,
        headers=settings.SAQ_HEADERS,
        json={"query": query, "variables": variables},
        timeout=15,
    )
    response.raise_for_status()
    payload = response.json()
    if payload.get("errors"):
        raise ValueError("SAQ GraphQL request failed")
    return payload["data"]["productSearch"]
```

Use a Django form to validate keyword length, page bounds, allowed filters and nonnegative prices with minimum <= maximum. Construct filters using a server-side allowlist of verified SAQ attribute codes. Never concatenate user input into GraphQL source. Handle timeouts, HTTP errors, malformed responses and empty results with appropriate messages. Do not expose upstream credentials to the browser.

## Search with database storage
When a customer chooses Add to collection, Django verifies the selected SKU and retrieves authoritative product details. Within a database transaction, use the unique SAQ code to create or update the Beverage record and create or update the authenticated user's CollectionItem according to the collection rules. Resolve the required Category relation before saving. Use POST, CSRF protection and ownership checks for mutations.

| SAQ response | Proposed database field |
|---|---|
| sku | Beverage.saq_code |
| name | Beverage.name |
| final price amount | Beverage.price |
| price currency | Beverage.currency |
| images URL | Beverage.image_url |
| url | Beverage.product_url |
| inStock | Beverage.in_stock |
| description | Beverage.description |
| verified origin/type attributes | Beverage.country / liquor_type |

The user's quantity and purchase price belong to CollectionItem, not the shared catalogue record. Keep purchase price independent of later catalogue price changes. Store synchronization time and handle missing attributes according to model constraints.

## Searching stored beverages
For saved collections, query PostgreSQL through the Django ORM, restricting CollectionItem records to the authenticated user. Apply keyword, country and price filters to related Beverage fields as appropriate. This searches locally stored products, not the entire SAQ catalogue.

## Recommended strategy
Use live API discovery and persist selected beverages. A cache may reduce repeated requests if permitted by the provider. Verify API access, rate limits and usage terms before production deployment. Postman and Apollo Explorer are development tools; Django makes runtime HTTP requests directly.

## Acceptance checks
Verify keyword search, filter accuracy, pagination, empty results, API failure handling, authenticated collection writes and duplicate prevention. Confirm the implementation against the final ERD and team-approved technology stack.
