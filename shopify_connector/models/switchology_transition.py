# Transitional: these fields moved to the switchology_shopify add-on
# (wolke6000/odoo-switchology). They stay defined here for one release, so the
# upgrade can validate the stored views that still name them before the add-on
# is loaded. Delete this file in the release after that upgrade ran.
# See docs/OCA-DEVIATIONS.md, "Extraction to switchology_shopify".

from odoo import fields, models


class ShopifyInstanceSwitchologyTransition(models.Model):
    _inherit = "shopify.instance"

    product_export_enabled = fields.Boolean(
        string="Export Products to Shopify",
        default=False,
        copy=False,
    )
    fulfillment_export_enabled = fields.Boolean(
        string="Export Fulfillments to Shopify",
        default=False,
        copy=False,
    )
    auto_confirm_order_date_from = fields.Datetime(
        string="Auto-confirm Orders From",
    )
