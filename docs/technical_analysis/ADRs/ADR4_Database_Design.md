# ADR 4: Four-entity logical database design

### Context
Cellaret must distinguish shared beverage information from personal ownership, quantity, purchase price and notes. The current logical ERD contains four entities and 38 fields.

### Decision
Retain USER, CATEGORY, BEVERAGE and COLLECTION_ITEM as the core logical entities. COLLECTION_ITEM resolves the many-to-many association between users and beverages and stores ownership-specific information.

| Relationship | Cardinality | Rationale |
|---|---|---|
| USER → COLLECTION_ITEM | 1:N | Each entry belongs to one user |
| CATEGORY → BEVERAGE | 1:N | Each beverage belongs to a category |
| BEVERAGE → COLLECTION_ITEM | 1:N | A shared beverage may appear in multiple collections |

### Alternatives and comparison
| Approach | Advantages | Trade-offs |
|---|---|---|
| Four core entities | Separates shared metadata and personal data | Requires joins and clear ownership rules |
| Duplicate beverage data per user | Simple initial retrieval | Redundancy and inconsistent updates |
| More lookup and purchase tables | Greater normalization and purchase history detail | More relationships and implementation scope |

### Justification
A shared BEVERAGE record avoids copying the same catalogue data for every user. COLLECTION_ITEM preserves personal purchase price separately from current catalogue price. CATEGORY supports classification and filtering. A nullable unique SAQ code permits manually entered beverages without a catalogue identifier. The four-entity approach is a manageable baseline, not a claim that every future feature fits four physical tables.

### Consequences and risks
- Benefits: reduced duplication, clear ownership and consistent catalogue updates.
- Costs: shared edits can affect multiple users; repeated purchases and deletion policies need agreement.
- Mitigation: restrict shared catalogue edits, enforce ownership, protect referenced beverages and categories from accidental deletion, and decide whether repeated purchases are separate entries or aggregated quantities before adding a uniqueness constraint on user and beverage.

### Implementation and verification
1. Translate the logical ERD into Django models and migrations.
2. Apply primary keys, foreign keys, unique constraints and appropriate nullability.
3. Validate quantity, purchase price and beverage attributes; distinguish unknown values from zero.
4. Test two users referencing the same beverage while maintaining independent collection entries.
5. Review deletion behavior and repeated-purchase requirements with the team.

### Acceptance criteria
The three relationships work, shared metadata is not duplicated unnecessarily, personal data remains isolated, and the physical schema is reconciled with the logical ERD.

### Evidence
[Entity relationship diagram](../ERD.md)

