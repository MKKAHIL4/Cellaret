# Database Design

## Overview

The database stores user accounts, products, cellars, bottles, notes, subscriptions,
conversations, messages, product error reports, and articles.

## Entities

### User
- id (PK)
- username
- email
- password
- first_name
- last_name

### Product
- id(PK)
- external_id
- name
- description
- category
- producer
- country
- region
- price
- alcohol_content
- volume
- vintage
- image_url

### Cellar
- id (PK)
- user_id (FK)
- name
- description
- created_at

### Bottle
- id(PK)
- cellar_id(FK)
- product_id(FK, nullable for private imports)
- name
- quantity
- purchase_date
- purchase_price


### BottleNote
- id(PK)
- bottle_id (FK)
- user_id(FK)
- content
- created_at

### Subscription
- id(PK)
- user_id(FK)
- status
- external_subscription_id
- start_date
- end_date

### Conversation
- id(PK)
- subscription_id (FK)
- started_at
- ended_at

### Message
-id(PK)
- conversation_id(FK)
-sender_id(FK)
-content
-sent_at

### ProductErrorReport
- id(PK)
- product_id(FK)
- user_id(FK)
- description
- status
- created_at

## Relationships

- User 1: N Cellar
- Cellar 1: N Bottle
- Product 1: N Bottle
- Bottle 1: N BottleNote
- User 1: N BottleNote
- Subscription 1: N Conversation
- Conversation 1: N Message
- User 1: N ProductErrorReport
- Product 1: N ProductErrorReport
- user 1: N Article

## Constraints 
- Every cellar must have an owner.
- Every bottle must belong to a cellar.
- A bottle must reference product or contain a private-import information.
- Quantity must be a positive integer.
- Saq external identifiers must be unique when present.







