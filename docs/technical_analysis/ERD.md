# Entity Relationship Diagram

Four logical entities, 38 fields. The editable Word version is [here](evidence/Cellaret-ERD.docx).

## Entity relationship diagram

<table>
<tr>
<td valign="top">
<table>
<tr><th colspan="3">USER</th></tr>
<tr><th>Key</th><th>Field</th><th>PostgreSQL type</th></tr>
<tr><td>PK</td><td>id</td><td>INTEGER</td></tr>
<tr><td>UQ</td><td>username</td><td>VARCHAR(150)</td></tr>
<tr><td>UQ</td><td>email</td><td>VARCHAR(255)</td></tr>
<tr><td>—</td><td>password_hash</td><td>VARCHAR(255)</td></tr>
<tr><td>—</td><td>role</td><td>VARCHAR(20)</td></tr>
<tr><td>—</td><td>created_at</td><td>TIMESTAMP</td></tr>
</table>
</td>
<td></td>
<td valign="top">
<table>
<tr><th colspan="3">CATEGORY</th></tr>
<tr><th>Key</th><th>Field</th><th>PostgreSQL type</th></tr>
<tr><td>PK</td><td>id</td><td>INTEGER</td></tr>
<tr><td>UQ</td><td>name</td><td>VARCHAR(100)</td></tr>
<tr><td>—</td><td>description</td><td>TEXT</td></tr>
</table>
</td>
</tr>
<tr><td align="center">1<br>│<br>N</td><td></td><td align="center">1<br>│<br>N</td></tr>
<tr>
<td valign="top">
<table>
<tr><th colspan="3">COLLECTION_ITEM</th></tr>
<tr><th>Key</th><th>Field</th><th>PostgreSQL type</th></tr>
<tr><td>PK</td><td>id</td><td>INTEGER</td></tr>
<tr><td>FK</td><td>user_id</td><td>INTEGER</td></tr>
<tr><td>FK</td><td>beverage_id</td><td>INTEGER</td></tr>
<tr><td>—</td><td>quantity</td><td>INTEGER</td></tr>
<tr><td>—</td><td>purchase_price</td><td>DECIMAL(10,2)</td></tr>
<tr><td>—</td><td>purchase_date</td><td>DATE</td></tr>
<tr><td>—</td><td>notes</td><td>TEXT</td></tr>
<tr><td>—</td><td>created_at</td><td>TIMESTAMP</td></tr>
<tr><td>—</td><td>updated_at</td><td>TIMESTAMP</td></tr>
</table>
</td>
<td align="center" valign="top">N ── 1</td>
<td valign="top">
<table>
<tr><th colspan="3">BEVERAGE</th></tr>
<tr><th>Key</th><th>Field</th><th>PostgreSQL type</th></tr>
<tr><td>PK</td><td>id</td><td>INTEGER</td></tr>
<tr><td>FK</td><td>category_id</td><td>INTEGER</td></tr>
<tr><td>UQ</td><td>saq_code</td><td>VARCHAR(30)</td></tr>
<tr><td>—</td><td>name</td><td>VARCHAR(255)</td></tr>
<tr><td>—</td><td>liquor_type</td><td>VARCHAR(100)</td></tr>
<tr><td>—</td><td>price</td><td>DECIMAL(10,2)</td></tr>
<tr><td>—</td><td>currency</td><td>CHAR(3)</td></tr>
<tr><td>—</td><td>alcohol_percentage</td><td>DECIMAL(5,2)</td></tr>
<tr><td>—</td><td>volume_ml</td><td>INTEGER</td></tr>
<tr><td>—</td><td>country</td><td>VARCHAR(100)</td></tr>
<tr><td>—</td><td>region</td><td>VARCHAR(100)</td></tr>
<tr><td>—</td><td>producer</td><td>VARCHAR(255)</td></tr>
<tr><td>—</td><td>color</td><td>VARCHAR(50)</td></tr>
<tr><td>—</td><td>taste_profile</td><td>VARCHAR(255)</td></tr>
<tr><td>—</td><td>description</td><td>TEXT</td></tr>
<tr><td>—</td><td>image_url</td><td>TEXT</td></tr>
<tr><td>—</td><td>product_url</td><td>TEXT</td></tr>
<tr><td>—</td><td>in_stock</td><td>BOOLEAN</td></tr>
<tr><td>—</td><td>source</td><td>VARCHAR(20)</td></tr>
<tr><td>—</td><td>last_synced_at</td><td>TIMESTAMP</td></tr>
</table>
</td>
</tr>
</table>

**Legend:** PK = Primary key; FK = Foreign key; UQ = Unique constraint; 1 = One; N = Zero or more.

**USER roles:** `user`, `subscriber`, `admin` (default: `user`).

## Relationships and constraints
- USER 1:N COLLECTION_ITEM; BEVERAGE 1:N COLLECTION_ITEM; CATEGORY 1:N BEVERAGE. Each child references exactly one parent; a parent may have zero or more children.
- USER and BEVERAGE are many-to-many through COLLECTION_ITEM. A catalogue product can be reused by multiple users.
- Proposed defaults: role `user`, quantity 1; restrict roles to `user`, `subscriber`, `admin`; quantity > 0; prices >= 0; alcohol percentage 0–100; volume > 0 when supplied.
- SAQ code is unique and nullable for manual products. Catalogue-only fields may be null when unavailable; do not invent missing values. Source distinguishes SAQ and manual records. Catalogue price is distinct from purchase price.
- Enforce ownership on collection operations. Decide deletion policy and whether repeated purchases use separate collection rows before implementation. Use timezone-aware timestamps in Django/PostgreSQL.
- USER is a logical application entity: Django authentication may introduce additional physical columns/tables. The password field represents a hash, never plaintext. `role` is the application role, not a replacement for Django staff/superuser flags.
- Single-role model assumes mutually exclusive account types. Billing and subscription history are out of scope for this design; revisit if required.
