# ADR 0001: Django Application Architecture
## Status

Accepted

## Context
Cellaret requires a web application that supports user authentication,
beverage browsing, personal cellar management, and database operations.

The project needs an architecture that is simple to develop, maintain, and extend.

## Decision

Django will be used for both frontend and backend development.
The application will follow Django's Model-template-View (MTV) architecture.

The frontend will use:
- HTML
- CSS
- JavaScript
- Django template Language

Django will handle:
- URL Routing.
- Application Logic.
- Database operations.
- User authentication
- Form Processing
- HTML rendering.

A separate frontend framework such as React will not be used.

## Consequences

### Advantages 
- One framework manages the application.
- No separate frontend application required.
- Django templates support html rendering.
- Built-in authentication and security features are available.
- Development and maintenance are simplified. 

### Disadvantages
- Frontend and Backend development are more closely connected.
- Complex frontend interactions may require additional JavaScript.

## Alternatives considered 

- Django with React.
- Django with separate javaScript frontend framework.

These alternatives were not selected because the project meet its requirements using Django templates.
