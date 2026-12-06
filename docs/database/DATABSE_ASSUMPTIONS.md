# Database Assumptions 

1. A user can own multiple cellars.
2. Each cellar belongs to one user.
3. A cellar can contain multiple bottles.
4. A bottle belongs to one cellar at time.
5. A product can be associated with multiple bottles.
6. private imports may not have SAQ product Identifiers.
7. Bottle Notes are stored separately from product information.
8. Subscription records belong to registered users.
9. COnversations belong to subscriptions.
10. Messages belong to conversations.

## Open Questions

- Should private imports have a separate Product entity?
- Can cellars be shared between users?
- Should individual bottles or bottle quantities can be tracker?
- Can users have multiple active subscriptions.
- How long should conversation records be retained.

## Conclusion
These assumptions form the initial database model.
The team must be able to approve unresolved questions before final database implementation.


## NOTE
-Note: if u have more questions pls add them and notify team members when modified.
