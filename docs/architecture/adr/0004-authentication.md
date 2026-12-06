# ADR User Authentication and Permission

## status
 Accepted 

##Context Cellaret requires user accounts to allow registered users to manage personal Cellars, Bottles, and Notes.

The application also requires different access levels for visitors, registered user, subscribers, and 
administrators.

## Decision

Django built-in authentication system will manage user authentication.
The application will use django authentication and permissions to control access to protected functionality.

The Ecxpected Roles are:
- Visitors 
- Registered User
- Subscriber
- Administrator


Django will handle:
- User registration.
- User login and logout.
- Password hashing.
- Authentication.
- Permission checks.
- Protected Application Views.

Additional permissions will be implemented where required by application functionality.

## Consequences

### Advantages
- Uses Django built-in authentication features.
- Reduces the need to implement authentication manually.
- Supports permission-based access control.
- Integrates with django views and models.
- Provides password security features.

### Disadvantages
- Additional permission rules must be configured. 
- Subscription-specific access requires additional application logic.

## Alternatives considered
- Implementing a custom authentication system.
- Using external authentication service.

Django authentication was selected because it is integrated into the
framework and meets the applications requirements.  
