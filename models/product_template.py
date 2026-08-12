from odoo import api, models
from odoo.osv import expression
import re


class ProductTemplate(models.Model):
    _inherit = "product.template"

    @api.model
    def name_search(self, name="", args=None, operator="ilike", limit=100):
        args = args or []

        if not name:
            return super().name_search(name=name, args=args, operator=operator, limit=limit)

        search = name.lower()
        search = re.sub(r'[×x\-]', ' ', search)

        words = re.findall(r'[a-zA-Z]+', search)
        numbers = re.findall(r'\d+', search)

        if not words and not numbers:
            return super().name_search(name=name, args=args, operator=operator, limit=limit)

        domain = []
        for w in words:
            domain = expression.AND([domain, [('name', operator, w)]])

        for n in numbers:
            domain = expression.AND([domain, [('name', operator, n)]])

        products = self.search(expression.AND([args, domain]), limit=limit)
        return [(p.id, p.display_name) for p in products]