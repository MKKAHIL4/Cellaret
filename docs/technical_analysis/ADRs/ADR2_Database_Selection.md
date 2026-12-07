# ADR 2: Database selection

### Context
Cellaret stores related accounts, categories, beverages and collection entries. It needs reliable relationships, precise monetary values and concurrent access in a shared deployment.

### Decision
Use PostgreSQL with Django ORM and migrations as the primary relational database. Keep environment-specific connection settings outside source control.

### Alternatives and comparison
| Database | Advantages | Trade-offs |
|---|---|---|
| PostgreSQL | Foreign keys, constraints, exact numeric types, transactions and concurrent access | Requires database service and configuration |
| SQLite | Minimal setup, useful for prototypes | Different concurrency and database behavior from shared deployment |
| MySQL/MariaDB | Mature relational alternatives | Additional team-specific configuration and compatibility decisions |
| MongoDB | Flexible document structure | Relational integrity and joins require a different modeling approach |

### Justification
The ERD is relational: a user owns collection entries, a beverage appears in many collections, and a category groups beverages. PostgreSQL enforces foreign keys and uniqueness and supports decimal values for prices rather than floating-point approximations. Transactions help preserve consistency during updates. Django migrations make schema changes reproducible across team environments. PostgreSQL is chosen for fit, not because other relational engines cannot support these requirements.

### Consequences and risks
- Benefits: consistent schema, reliable constraints and efficient relational queries.
- Costs: local setup, credentials, migration coordination and backups.
- Mitigation: provide setup instructions, use environment variables, review migrations in pull requests, test against PostgreSQL and verify backup restoration before deployment.

### Implementation and verification
1. Configure a development database and separate test database.
2. Define Django models and migrations; apply them from a clean database.
3. Enforce unique identifiers, foreign keys and checks for positive quantity, nonnegative prices and valid alcohol percentages where present.
4. Test invalid inserts, transaction rollback and representative collection queries; add indexes based on query needs.

### Acceptance criteria
A clean migration succeeds, relational constraints reject invalid records, monetary values retain precision, and team members can reproduce the setup.

