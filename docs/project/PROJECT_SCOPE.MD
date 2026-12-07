# Cellaret - Project Scope

## 1. Project Overview

Cellaret is a web-based beverage management application designed to help users discover,
organize, and manage their personal beverage collection.

The application supports alcoholic and non-alcoholic beverages. Users can browse a public beverage catalogue, manage their personal cellar
and private beverages, and maintain personal notes.

## 2. Project objectives
- Provide a centralized beverage management platform.
- Allow User to discover and explore beverages.
- Provide personal cellar management.
- Allow users to add private beverages.
- Integrate the SAQ product catalogue.
- Provide search, filtering, and sorting functionality.
- Allow users to maintain personal tasting notes.
- Introduce premium subscriptions an sommelier services.
- Provide Administrative management tools.
- Develop a responsive and accessible interface.

## Project Scope

### 3.1 User Authentication
- User registration.
- User login and logout.
- Password management
- User profile management.
- Authentication and authorization.

### 3.2 Public Beverage Catalogue
- Browse available beverages.
- View beverage description and details.
- Search beverages by name.
- Filter beverages by category and characteristics.
- Sort catalogue results.

### 3.3 Personal Cellar Management
- Create and manage personal cellar.
- Add beverages to a personal collection.
- Edit beverage information.
- Remove beverages from a collection.
- Track bottle quantities.
- Organize personal collection.

### 3.4 Private Beverage Management
- Add beverage that are not available in the public catalogue.
- Store privately added beverage information.
- Edit delete private beverages
- Associate private beverages and their owners.

### 3.5 Beverage Notes
- Add personal notes to beverages.
- Record tasking impressions.
- Store personal observations.
-Edit and delete existing notes.

### 3.6 SAQ API Integration
- Connect to the SAQ product catalogue.
- Retrieve available beverage information.
- Use GraphQl queries to request product data.
- Map external API fields to Cellaret database fields.
- Display retrieved product information.
- Handle API errors and unavailable responses

### 3.7 Sommelier Service
- Provide access to sommelier-related services.
- Support communication between user and sommelier.
- Provide beverage-related assistance.

### 3.8 Subscription Management
- Provide Subscription options.
- Support premium functionality.
- Manage subscription-related information.

### 3.9 Administration
- Manage registered users.
- Manage public catalogue information.
- Maintain application content.
- Manage administrative permissions.

## 4. Target Users
| User Type | Description |
|---|---|
| Guest | Browse publicly available beverage information. |
| Registered User | Manages personal cellar and beverage collection. |
| Premium User | Accesses additional subscription-based services. |
| Sommelier | Provides beverage expertise and assistance. |
| Administrator | Manages users, catalogue information, and application content. |

## 5. Technical Scope
| Component | Technology |
|---|---|
| Backend | Django |
| Programming language | Python |
| Frontend | HTML CSS |
| Database | Relational Database|
| External API | SAQ GraphQL API |
| Version Control | Git and Github |
| Continuous Integration | Github Actions |

## 6. Project Constraints
- Development must follow the academic project requirements.
- SAQ API access depends on valid credentials and availability.
- External API integration must follow provider documentation.
- User information must be protected.
- Private cellar information mus only be accessible to authorized users.
- Development must follow the team's Git workflow.
- Application documentation must remain up to date.

## 7. Project deliverables
- Project requirements documentation.
- Entity Relationship Diagram(ERD).
- Database design documentation.
- Application architecture documentation.
- Architecture Decision Records(ADRS).
- User personas. 
- UI/UX Mockups.
- SAQ API integration documentation.
- Application functionality.
- Installation instructions.
- CI and code quality configuration.
- Deployment documentation.
- Testing and documentation.

## 8. Out of Scope
The following features are not included in the initial project scope unless approved later.

- Native Android and IOS applications.
- Direct alcoholic beverage purchasing and delivery.
- Physical retail inventory synchronization.
- Ai- base beverage recommendations.
- Additional external retailer integrations beyond the planned SAQ Integrations.

## 9. Notes and Assumptions
- Cellaret supports both alcoholic and non-alcoholic beverages.
- The SAQ API is an external data source and it is not controlled by the Cellaret development team.
- API Credentials must be stored securely using environment variables.
- Private beverages must remain associated with their respective owners.
- Premium functionality depend on the final approved project requirements.
- The exact frontend technology and database configuration must follow the approved architecture decisions.
- Features may be adjusted according to project Milestones and available development time.



