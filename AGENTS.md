# Review policy

- State flags such as `busy` must be restored on every success and error path.
- `Destination.MENU` must never retain a table/category marker.
- Subcategories are loaded only for `Destination.CATEGORY`.
- A change is not verified unless the configured deterministic command actually ran.
