# Multi Keyword Product Search

An Odoo 18 addon that improves product search by allowing users to search with multiple keywords and numeric values in any order.

## Overview

Odoo's standard product search works well for conventional product names, but searching real-world inventory data can become difficult when product names contain combinations of:

- Multiple descriptive words
- Product dimensions
- Numeric identifiers
- Mixed text and numbers
- Different keyword ordering

This addon improves the `product.template` search behavior by splitting a search query into individual keywords and numbers, then requiring all extracted terms to be present in the product name.

## Example

Suppose the product catalog contains:

```text
25mm Steel Pipe
Steel Pipe 32mm
25mm PVC Pipe
Copper Steel Pipe 25mm
```

A user can search:

```text
steel pipe 25
```

The query is processed into:

```text
steel
pipe
25
```

The addon then searches for products whose names contain all three terms, regardless of their order.

For example:

```text
25mm Steel Pipe
```

matches the search.

The following search can also produce the same relevant results:

```text
25 pipe steel
```

---

## Features

### Multi-keyword search

Search using multiple words at the same time.

```text
steel pipe 25
```

is treated as multiple search terms rather than one rigid phrase.

### Order-independent matching

Keywords can be entered in different orders.

```text
steel pipe 25
pipe 25 steel
25 steel pipe
```

can all produce the same relevant results.

### Alphanumeric search

The search parser separates alphabetic and numeric portions of the query.

For example:

```text
steel pipe 25 x 6
```

can be interpreted as:

```text
steel
pipe
25
6
```

### Dimension-friendly normalization

Common dimension separators such as:

```text
25x6
25 x 6
25×6
25-6
```

are normalized before the search terms are constructed.

### Odoo ORM integration

The addon extends Odoo's standard:

```python
product.template
```

model and customizes its:

```python
name_search()
```

method.

It uses Odoo's domain expression utilities rather than manually filtering records in Python.

### Safe fallback

If no search term is provided, the standard Odoo search behavior is preserved.

If no products match, the method safely returns an empty result.

---

## How It Works

The search process can be summarized as:

```text
User Query
    │
    ▼
Normalize Search Input
    │
    ▼
Extract Words and Numbers
    │
    ▼
Build Odoo Search Domain
    │
    ▼
Search product.template
    │
    ▼
Return Matching Products
```

For example:

```text
"Steel Pipe 25 x 6"
```

is converted into search terms similar to:

```text
steel
pipe
25
6
```

The module constructs an Odoo domain requiring every extracted term to match the product name.

Conceptually:

```text
name contains "steel"
AND
name contains "pipe"
AND
name contains "25"
AND
name contains "6"
```

---

## Technical Implementation

The addon extends the Odoo product template model:

```python
class ProductTemplate(models.Model):
    _inherit = "product.template"
```

The customized `name_search()` method:

1. Handles empty search input using the standard Odoo implementation.
2. Normalizes common separators.
3. Extracts alphabetic terms.
4. Extracts numeric terms.
5. Builds an Odoo domain using `expression.AND()`.
6. Searches `product.template`.
7. Returns matching product IDs and display names.

The implementation uses Odoo's ORM and domain expression system.

---

## Project Structure

```text
product_multi_keyword_search/
│
├── __init__.py
├── __manifest__.py
├── README.md
├── LICENSE
├── .gitignore
├── tests/
└── models/
    ├── __init__.py
    └── product_template.py
```

The addon intentionally has a small footprint and does not require external Python packages.

---

## Requirements

* Odoo 18.0
* Python version supported by Odoo 18
* Standard Odoo `product` module

### Odoo Dependency

```text
product
```

No additional third-party Python dependencies are required.

---

## Installation

### 1. Clone the repository

```bash
git clone git@github.com:Naved4442/odoo-multi-keyword-product-search.git
```

### 2. Add the module to your Odoo addons path

Place the module inside one of your configured custom addons directories.

For example:

```text
custom_addons/
└── product_multi_keyword_search/
```

Make sure the directory containing the module is included in Odoo's `addons_path`.

### 3. Restart Odoo

Restart the Odoo server after adding the module.

### 4. Update the Apps List

Enable Developer Mode and navigate to:

```text
Apps → Update Apps List
```

### 5. Install

Search for:

```text
Multi Keyword Product Search
```

and install the module.

No additional configuration is required.

---

## Usage

After installation, product searches automatically use the enhanced keyword matching behavior wherever Odoo performs a `name_search()` on `product.template`.

For example:

```text
Search:
steel pipe 25
```

The addon searches for products containing:

```text
steel
AND
pipe
AND
25
```

This is particularly useful for inventory catalogs where product names contain technical specifications, dimensions, or multiple identifying attributes.

---

## Limitations

The current implementation has the following limitations:

* Matching is performed against the product `name` field.
* All extracted search terms must be present for a product to match.
* Alphabetic and numeric tokens are extracted separately.
* Highly specialized identifiers may require additional normalization.
* The current implementation does not independently search barcode or internal reference fields.
* Fuzzy matching and typo correction are not currently implemented.

---

## Future Improvements

Potential improvements include:

* [ ] Search product internal reference (`default_code`)
* [ ] Search product barcode
* [ ] Configurable searchable fields
* [ ] Fuzzy matching
* [ ] Typo-tolerant search
* [ ] Configurable AND / OR search behavior
* [ ] Improved dimension parsing
* [ ] Search weighting and relevance ranking
* [ ] Automated Odoo integration tests

---

## Contributing

Contributions and improvements are welcome.

### Development Workflow

Fork the repository and create a feature branch:

```bash
git clone git@github.com:Naved4442/odoo-multi-keyword-product-search.git
cd odoo-multi-keyword-product-search

git checkout -b feature/your-feature
```

Make your changes, test them against an Odoo 18 environment, and commit:

```bash
git add .
git commit -m "Improve product keyword search"
```

Push the branch:

```bash
git push origin feature/your-feature
```

Then open a Pull Request.

### Before submitting a Pull Request

Please verify:

* The module installs successfully.
* Existing product search behavior is not unnecessarily broken.
* Python code follows reasonable Odoo/Python conventions.
* No generated files or environment-specific files are committed.
* Changes are documented where appropriate.

---

## License

This project is licensed under the **GNU Lesser General Public License v3.0**.

See the [LICENSE](LICENSE) file for the complete license text.

---

## Author

**Naved4442**

GitHub:

[https://github.com/Naved4442](https://github.com/Naved4442)

---

## Acknowledgements

This addon is built for the Odoo framework and integrates with Odoo's standard product and ORM APIs.

---

**Built to make product search faster, simpler, and more flexible.**
