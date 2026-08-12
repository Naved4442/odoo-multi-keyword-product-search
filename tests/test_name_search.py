from odoo.tests.common import TransactionCase

class TestProductMultiKeywordSearch(TransactionCase):

    def setUp(self):
        super(TestProductMultiKeywordSearch, self).setUp()
        self.ProductTemplate = self.env['product.template']
        
        # Create mock products
        self.product_1 = self.ProductTemplate.create({
            'name': 'Steel Pipe 25mm',
        })
        self.product_2 = self.ProductTemplate.create({
            'name': 'Pipe (Steel) - 25',
        })
        self.product_3 = self.ProductTemplate.create({
            'name': 'Steel Rod 25mm',
        })

    def test_multi_keyword_search(self):
        # Should match both product 1 and product 2
        results = self.ProductTemplate.name_search(name='steel pipe 25')
        result_ids = [res[0] for res in results]
        
        self.assertIn(self.product_1.id, result_ids)
        self.assertIn(self.product_2.id, result_ids)
        self.assertNotIn(self.product_3.id, result_ids)

    def test_numeric_keyword_search(self):
        # Should match all 25mm products
        results = self.ProductTemplate.name_search(name='25')
        result_ids = [res[0] for res in results]
        
        self.assertIn(self.product_1.id, result_ids)
        self.assertIn(self.product_2.id, result_ids)
        self.assertIn(self.product_3.id, result_ids)

    def test_empty_search(self):
        # Should return everything (standard limit)
        results = self.ProductTemplate.name_search(name='')
        self.assertTrue(len(results) >= 3)

    def test_no_match_search(self):
        # Should return nothing
        results = self.ProductTemplate.name_search(name='wooden pipe 25')
        self.assertEqual(len(results), 0)

    def test_preservation_of_args(self):
        # Test if additional args are applied correctly
        args = [('id', '=', self.product_1.id)]
        results = self.ProductTemplate.name_search(name='steel', args=args)
        
        self.assertEqual(len(results), 1)
        self.assertEqual(results[0][0], self.product_1.id)
