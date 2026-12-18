# SAQ API Research

## 1.Overview 
Cellaret will use the SAq Catalog Service to retrieve beverage information
and display products in its public catalog. 

The SAQ API uses GraphQL to request specific product information.
The integration will allow Cellaret to retrieve product information and use it within its beverage catalogue.

## 2. API EndPoint
The SAQ catalog service uses the following GraphQL endpoint:
`https://catalog-service.adobe.io/graphql`

## 3. HTTP Method
The API uses the HTTP POST Method.

GraphQl queries are sent in the request body.

## 4. Required Headers

The API requires the following HTTP headers:
| Header | Purpose |
|---|---|
| `x-api-key | API Authentication |
| `magneto-customer-group` | Identifies the customer group |
| `magneto-environment-id` | Identifies the API environment |
| `magneto-store-code` | Identifies the store |
| `magneto-store-view-code`| Identifies the store view |
| `magneto-website-code` | Identifies the website |

### Store Configuration
The following store configuration was supplied for the project:

| Header | Value |
|---|---|
| `magneto-store-code` | `main_website_store` |
| `magneto-store-view-code` | `fr` |
| `magneto-website-code` | `base`|

Api credentials and environment-specific values must be stored in the environment variables.

They must not be committed to the public GitHub repository.

## 5. GraphQl Integration

GraphQl allows cellaret to request product information from the SAQ Catalogue.

The Django backend will communicate with the SAQ endpoint and process the returned information.

The Integration process will follow these steps:
1. Prepare a GraphQL
2. Include the required HTTP headers.
3. Send the request to the SAq endpoint.
4. Receive the JSON response.
5. Extract the relevant product information.
6. Map the returned information to Cellaret product fields.
7. HAndle Errors and missing information.

## 6. Expected Product Information 

The integration will investigate the availability of the following product information.

| Information | Description |
|---|---|
| Product ID | Unique external product identifier |
| SKU | SAQ Product reference |
| Name | Product Name |
| Description | Full Product Description |
| Short Description | Short Product Summary |
| URL | SAQ product page |
| Images | Product Images URL |
| Price | Product price |
| Currency | Currency associated with the price |
| Attributes | Additional product characteristics |

Additional catalogue information required by the Cellaret includes:
- Category
- Country
- Region
- Producer
- Alcohol percentage
- Bottle Size
- Vintage
- Grape Variety
- Taste Tags

The availability and exact field names of these additional attributes 
must be verified against the actual SAQ API response. 

## 7. Data Mapping
SAQ product information will be mapped to the corresponding fields in Cellaret's Product entity.

The initial mapping is:
| SAQ Information | Cellaret Field |
|---|---|
| `id` | `saq_id` |
| `sku` | `sku` |
| `name` | `name` |
| `description` | `description` |
| `shortDescription` | `short_description` |
| `url` | `saq_url` |
| `images.url` | `image_url` |
| `price.final.amount.value` | `price` |
| `price.final.amount.currency` | `currency` |
| `attributes` | `attributes` |

The mapping is a proposed starting point and must be confirmed using an actual API response.

## 8. Error Handling

The Integration must account for the possible API errors.

Examples include:

- Invalid API credentials.
- Missing required headers.
- Invalid GraphQL queries.
- Unavailable products.
- Missing Product attributes.
- Network connection failure
- SAQ Service unavailability.

The Django backend handle these errors without causing the Cellaret application to become unavailable.
## 9. Security Consideration
API Credentials must be protected.

The following practices will be used :
- Store API credentials in environment variables.
- Keep local `.env` files out of git.
- Provide an `.env.example` file containing variable names only.
- Never expose API credentials in frontend code.
-Send API requests through the Django backend.

## 10. Limitations and Verifications

The exact SAQ GraphQl schema and available product attributes must be confirmed by sending
requests to the actual endpoint.
The sample GraphQl query is starting template has not been confirmed as a successful SAQ request.

Before implementation, the Team Must Verify:
- Whether the query is accepted by the SAQ endpoint.
- Which product fields are returned.
- Whether product prices and images are returned.
- How catalogue is performed.
- How missing or unavailable products are handled.

## 11. Conclusion

The SAQ catalogue service will be investigated as the external source for cellaret's beverage catalogue.

GraphQl will be used to request product information.

The Django backend will manage communication with the SAQ API, process the returned data,
and make the relevant  product information available to Cellaret.

The actual API response must be verified before finalizing the integration and data mapping.

