# Application Architecture 
## 1. Overview

Cellaret will use Django for both frontend and backend development.

The application will follow a monolithic architecture, meaning that frontend, backend,
 authentication, and database operations will be managed within one Django project.

Hence: as discussed React will not be used.

## 2. Technology Stack
| Component | Technology | Purpose |
|---|---|---|
| Backend | Django | Application logic and request handling |
| Frontend | HTML, CSS, JavaScript | User Interface |
| Templates | Django Template language | Dynamic HTML rendering |
| Database | PstgreSQL (planned)| Store Application data |
| ORM | Django ORM | Database operations |
| External API | SAQ GraphQL API | Retrieve beverage catalog data |
| Authentication | Django Authentication | User Accounts and Permissions |
| Testing | Django Test Framework | Application Testing |
| Code Quality | Ruff | Linting and Formatting |

## Django Architecture

Cellaret will follow Django's Model-Template-View (MTV ) architecture.

### Models
Models define the database structure and relationships.

Maintain entities include:
- User
- Product
- Cellar
- Bottle
- Bottle Note
- Subscription
- Conversation
- Message
- ProductErrorReport
- Article


### Views
Views process HTTP requests, execute application logic, interact with models, and return responses.

Examples:
- Display the beverage catalog.
- Search and filter products.
- Display product details
- Manage personal cellars.
- Add and remove bottles.
- Manage user accounts.
- Manage subscriptions.

### Templates
Django templates generate the HTML pages displayed in the browser.

Examples:
- Home page
- Product catalog
- Product details
- login and registration
- user dashboard
- Personal cellar
- Subscription pages

## 4. Request Flow
1. A user accesses a page through the browser.
2. Django receives the HTTP request.
3. Url Routing directs the request to the appropriate view.
4. The view processes the request and interacts with models when necessary.
5. Django ORM communicates with database.
6. The view passes information to a Django template.
7. Django renders the HTML response.
8. The browser displays the page.

## 5. Database Architecture
Django ORM will manage database operations and relationships.

The database will store:
- User accounts and permissions.
- Beverage products.
- Personal cellars.
- Individual bottle records.
- Bottle notes.
- Subscriptions and conversations.
- Product error reports.
- Articles.

Entity relationships will be defined using Django model fields and foreign keys.

## 6. SAQ API Integration 
Cellaret will communicate with the SAQ GraphQL to retrieve beverage catalog information.
Django will handle external API requests on the server side.

The integration will:
- Send GraphQl queries to the SAQ Catalog Service.
- Use the required API headers and credentials. 
- Retrieve available product information.
- Map SAQ data to Cellaret's Product model.
- Handle API errors and unavailable responses.

API credentials will be stored in environment variables and excluded from version control.
The Exact GraphQl fields and data mapping must be verified through API Testing.

## 7. Authentication and Permissions
Django built-in authentication system will manage user accounts.

The application will support the following roles:
- Visitors: browse the public beverage catalog. 
- Registered Users: manage accounts, cellars, bottles, and personal notes.
- Subscribers: Access subscription features and sommelier conversations.
- Administrators: Manage products, users, reports, and articles.

Access restrictions will be enforced through Django authentication and permissions.

## 8. Security
The application will use Django security feature, including:
- CSRF protection.
- Password Hashing
- Authentication and authorization.
- Input validation.
- Environment variables for private user information.
- Protection of private user information.
- Secure handling of external API Credentials.

## 9. Architectural Decision

Django will manage both frontend and backend functionality instead of using react Application. 

This Approach:
- Reduces the complexity of maintaining separate applications.
- Uses Django TEmplates for dynamic HTML RENDERING.
- Simplifies database operations through Django ORM.
-Uses Django's Built-in-authentication and security features.
-Keeps application development within one framework.

## 10. Conclusion
Cellaret will use a monolithic Django architecture. The frontend will be built by HTML, CSS, JavaScript, and Django templates, while Django will handle application logic, authentication logic, authentication routing, database operations, and SAQ API integration.

The architecture provides a straight-forward structure for developing maintaining Cellaret.












Sommelier chat:
Provides the communication and conversation history.

## Request Flow

1. 
2.
3.
4.
5.
6.
7.
