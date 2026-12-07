# ADR 5: Authentication and role based access control

### Context
Cellaret needs secure accounts and differentiated access for users, subscribers and administrators. The current logical USER entity contains a single role field.

### Decision
Use Django authentication, session management and password hashing. Define a mutually exclusive application role with values `user`, `subscriber` and `admin`, defaulting to `user`. Enforce permissions on the server for every protected operation. Use a custom Django user model from the start if needed to support the role and unique email requirements.

### Alternatives and comparison
| Approach | Advantages | Trade-offs |
|---|---|---|
| Single application role | Simple role assignment and testing | Cannot represent overlapping roles independently |
| Separate subscriber flag and admin permissions | Supports overlapping privileges | More combinations to validate |
| Django groups and permissions | Flexible granular authorization | Requires additional permission configuration |
| Separate subscription entity | Supports billing, expiry and history | Additional scope and lifecycle complexity |

### Justification
A single role matches the current ERD and simplifies the initial permission model if roles are mutually exclusive. Django's established authentication avoids implementing password storage and session handling from scratch. The logical password_hash field represents Django-managed hashed credentials, not a separate plaintext password field. Django staff and superuser flags remain separate from the application role; admin access must be explicitly authorized.

### Proposed permission baseline
| Operation | User | Subscriber | Admin |
|---|---|---|---|
| Manage own collection | Yes | Yes | Yes |
| Subscriber-only features | No | Yes | Subject to agreed policy |
| Manage shared catalogue and accounts | No | No | Authorized admin only |
| Modify another user's private collection | No | No | No by default |

Specific subscriber benefits and administrative scope remain implementation requirements to clarify; this table is a proposed permission baseline, not an established assignment requirement.

### Consequences and risks
- Benefits: straightforward role checks and established authentication security.
- Costs: overlapping roles, billing and subscription history may require a later model change.
- Mitigation: never accept elevated roles from public registration; restrict role changes to authorized workflows; use CSRF protection, secure cookies in production and object-level ownership checks. Avoid logging credentials.

### Implementation and verification
1. Configure the user model before initial migrations and use Django password APIs.
2. Implement login, logout and registration with default user role.
3. Centralize role checks and filter collection queries by authenticated owner.
4. Test anonymous access, cross-user access, privilege escalation and authorized admin operations.
5. Define subscription activation, expiration and permissions before implementing subscriber features; introduce a subscription entity if billing/history is required.

### Acceptance criteria
Passwords are hashed, public registration cannot elevate privileges, unauthorized requests are denied, and the permission matrix and subscription rules are documented and tested.

