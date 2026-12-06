# ADR 0003: SAQ GraphQL API Integration

## Status
Proposed

## Context
Cellaret requires a beverage catalog containing product information.

THE SAQ Catalog Service provides an external graphQl API that can be used to retrieve beverage information.

The application needs to retrieve product data and store the relevant information in its own database.

## Decision 
Django will communicate with the SAQ GraphQl API from the server side.

The API endpoint is:
https://catalog-service.adobe.io/graphql

Django will handle :
- Sending GraphQl requests.
- Providing the required API headers.
- Handling API credentials through environment variables.
- Processing API responses.
- Mapping available SAQ fields to the Cellaret Product Model.
- Handling API Errors.

The SAQ API credentials will not be stored directly in the source code.....maybe it will depending on the progress and the understanding of the subject so this might be subject to change. 

## Consequences

### Advantages
- Provide access to external beverage catalog information.
- Reduces the need to manually enter catalogue products.
- Keeps API credentials on the server side.
- Allows SAQ data to be integrated with Cellaret's database.

### Disadvantages 
- Depends on the availability of the external API.
- Requires API authentication
-Changes to the SAQ API may require application updates.
-Some product attributes may not be available through the API.

## Alternative Considered
- Scrapping the SAQ Catalog.
- Using a different external beverage catalogue.

The SAQ GraphQl API was selected because it is the external catalogue service specified for the project.

## Verification Required

The Available GraphQl fields, product attributes, and data mapping must be verified through actual API requests.