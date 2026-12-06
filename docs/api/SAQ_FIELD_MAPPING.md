# SAQ Field Mapping

## 1. Overview
This document describes how product information returned by the SAQ GraphQL API will be mapped to
 Cellaret's Product Entity.
 
The objective is to identify the relationship between external SAQ product fields and the
corresponding fields required by Cellaret.

## 2. Product Field Mapping

The initial mapping is:

| SAQ API Field | Cellaret Field | Description | 
|---|---|
| `id` | `saq_id` |  Unique external product identifier |
| `sku` | `sku` | SAQ Product reference | 
| `name` | `name` | Product Name |
| `description` | `description` | Full Product Description |
| `shortDescription` | `short_description` | Short Product Description |
| `url` | `saq_url` | SAQ product page|
| `images.url` | `image_url` | Product Images URL |
| `price.final.amount.value` | `price` | Current Product price |
| `price.final.amount.currency` | `currency` | Price Currency |
| `attributes` | `attributes` | Additional product characteristics |


## Additional Catalogue attributes

Cellaret requires additional information to support product filtering and organization.

The Availability amd exact SAQ Field names for these attributes must be verified.

| Cellaret Information | SAQ API Availability |
|---|---|
| Category | To Verify |
| Country | To Verify |
| Region | To Verify |
| Producer | To Verify |
| Alcohol Percentage | To Verify |
| Bottle size | To Verify |
| Vintage | To Verify|
| Grape Variety | To Verify |
| Taste tags | To Verify |

## 4. Mapping Rules 
- SAQ product identifiers must be stored to identify external products.
- SKU Values must distinguish SAQ Catalogue Product.
- Product names and description must be mapped to their corresponding fields.
- Product images should be stored as Url's when available.
- Prices must preserve their associated currency.
- Additional attributes must be verified before being mapped to specific fields.
- Missing optional values must be handled without causing application errors.

## 5. Data ownership

SAQ Catalogue information is external product data.

Cellaret may store a local copy of relevant SAQ product information for catalogue display and cellar management.

Private user imports must remain distinguishable from products synchronized from SAQ.

## 6. Verification requirements
Before implementing the integration, the team must test the GraphQl query and inspect the actual API response.

The following information must be confirmed.

- Which product fields are returned.
- Which attributes are available.
- Whether country and region information is provided.
- Whether producer and category information is available.
- Whether alcohol percentage and bottle size are available.
- Whether vintage and grape variety information is provided.
- Whether product prices and images are returned.

## 7. Conclusion

Tjhe field mapping provides an initial structure for transferring SAQ Product information into the Cellaret.
