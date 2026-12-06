# ADR 0002: Database Selection

## Status
Proposed

## Context

Cellaret requires a relational database to store user accounts, beverage,products,
personal, cellars, bottle records, subscriptions, and other application information.

The database must support relationships between different entities with and work with Django ORM.

## Decision

PostgreSQl is proposed database for the Cellaret.
Django ORM will manage database queries, relationships, and migrations.

The database will contain the main entities:
- User
- Product
- Cellar
- Bottle
- BottleNote
- Subscription
- Conversation
- Message
- ProductErrorReport
- Article

Foreign Keys and other relational fields will define the relationships between entities.

## Consequences

### Advantages
- Supports relational data structure.
- Integrates with Django ORM.
- Supports complex database queries.
- Provides reliable data management.
- Can support future Application Growth.

### Disadvantages
- Requires database installation and configuration.
- Requires database credentials and connection settings.
- Add some setup requirements for developers.

## Alternatives considered
-SQLLite
-MySQL

PostgreSQL is the proposed choice because of its relational database capabilities and Django compatibility.

The final selection must be confirmed against the actual project configuration.
