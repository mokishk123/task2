from odoo import models, fields, api


class SalesOrderInherit(models.Model):
    _inherit = 'sale.order'

    creator = fields.Char('Creator')

    def action_create_invoice(self):

        print("Button was clicked!")

