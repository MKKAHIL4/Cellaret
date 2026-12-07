# Cellaret - Feature Backlog

## 1. Overview

This document contains the prioritized list of features, improvements, and development tasks planned for the Cellaret application.

The backlog helps the development team organize work, identify priorities, and track features throughout the project.

## 2. Priority Levels

| Priority | Description |
|---|---|
| High | Essential functionality requirement for the application. |
| Medium | Import functionality that improves the user experience. |
| Low | Additional functionality that can be implemented later. |

## 3. Featuring Backlog
### 3.1 User Authentication and Accounts

| ID | Feature | Description | Priority | Status |
|---|---|---|---|---|
| F001 | User registration | Allow new users to create an account.| High | Planned |
| F002 | User Login | Allow registered users to access their accounts. | High | Planned |
| F003 | User Logout | Allow users to securely end their session. | High | Planned |
| F004 | Password Management | Allow users to manage and reset their password. | Medium | Planned |
| F005 | User Profile | Allow users to view and update profile information. | Medium | Planned |

### 3.2 Public Beverage Catalogue

| ID | Feature | Description | Priority | Status |
|---|---|---|---|---|
| F006 | Beverage Catalogue | Display available beverages. | High | Planned |
| F007 | Beverage Details | Display detailed beverage information. | High | Planned |
| F008 | Beverage Search | Search beverages by name. | High | Planned |
| F009 | Beverage Filtering | Filter beverages by category, and characteristics. | Medium | Planned |
| F010 | Beverage Sorting | Sort catalogue by results. | Medium | Planned |


### 3.3 Personal Cellar Management

| ID | Feature | Description | Priority | Status |
|---|---|---|---|---|
| F011 | Create personal cellar | Allow users to create their won cellar.| High | Planned |
| F012 | Add Beverage | Add beverages to a personal collection. | High | Planned |
| F013 | Edit Beverage | Modify beverage information. | High | Planned |
| F014 | Remove Beverage | Remove beverages from a collection. | Medium | Planned |
| F015 | Bottle Quantity | Track the Quantity of each beverage.| Medium | Planned |
| F016 | Organize Collection | Organize beverages in personal cellar. | Medium | Planned |

### 3.4 Private Beverage Management

| ID | Feature | Description | Priority | Status |
|---|---|---|---|---|
| F017 | Add private beverage | Add beverages unavailable int the public catalogue. | High | Planned |
| F018 | Edit private beverage | Update privately added beverage information. | Medium | Planned |
| F019 | Delete private beverage | Remove privately added beverages. | Medium | Planned |

### 3.5 Beverage Notes

| ID | Feature | Description | Priority | Status |
|---|---|---|---|---|
| F020 | Add notes | Allow users to create their won cellar.| High | Planned |
| F021 | Edit notes | Allow users to update existing notes. | Medium | Planned |
| F022 | Delete notes | Modify beverage information. | low | Planned |

### 3.6 SAQ API Integration

| ID | Feature | Description | Priority | Status |
|---|---|---|---|---|
| F023 | SAQ API Connection | Connect to the SAQ GraphQl API. | High | Planned |
| F024 | Product Retrieval | Retrieve beverage information from SAQ | High | Planned |
| F025 | Field Mapping | Map SAQ product fields to Cellaret data fields. | High | Planned |
| F026 | Product Display | Display Retrieved SAQ products in the application. | High | Planned |
| F027 | API Error Handling | Handle unavailable responses and API errors. | Medium | Planned |

### 3.7 Sommelier Services

| ID | Feature | Description | Priority | Status |
|---|---|---|---|---|
| F028 | Sommelier Access | Provide access to sommelier services.| Medium | Planned |
| F029 | Sommelier Communication | Support communication between users and sommelier. | Medium | Planned |


### 3.8 Subscription Management

| ID | Feature | Description | Priority | Status |
|---|---|---|---|---|
| F030 | Subscription Options |Provide available subscription plans. | High | Planned |
| F031 | Catalogue management | Manage public beverage catalogue information. | High | Planned |
| F032 | Administrative Permissions | Control Administrative Access. | High | Planned |

### 3.9 Administration

| ID | Feature | Description | Priority | Status |
|---|---|---|---|---|
| F033 | User Management | Allow Administrators to manage users. | High | Planned |
| F034 | Catalogue Management | Manage public beverage catalogue information. | High | Planned |
| F035 | Administrative Permissions  | Control administrative access. | High | Planned |

## 4. Development Priorities 

The recommended implementation order is :
1. Project setup and application architecture.
2. Database design and models.
3. User authentication and permissions.
4. Public beverage catalogue.
5. Personal Cellar management.
6. Private beverage management.
7. SAQ API integration.
8. Beverage notes.
9. Sommelier services.
10. Subscription Management.
11. Administration.
12. testing and deployment.

## 5. Backlog management
The backlog will be reviewed and updated throughout development.

Possible tasks statuses include:
 - Planned: feature has been identified but work has not started.
 - To Do: Feature is ready for development.
 - In Progress: Development is currently underway.
 - Blocked: Work cannot Continue because of a dependency issue.
 - Review: Implementation is awaiting review.
 - Done: Feature has been completed and verified.

 ## 6. Notes and Assumptions
 - Feature priorities may change according to project requirements and milestones.
 - Features marked as planned are proposed backlog items, not confirmation that implementation has started. 
 - The SAQ integration depends on external API access and valid credentials.
 - Premium subscriptions and sommelier services must follow the final approved project requirements.
 - The development team should assign each task to a responsible member.
 - Completed features should be tested before being marked as done.
 - The backlog should be synchronized with the team's project management board.




