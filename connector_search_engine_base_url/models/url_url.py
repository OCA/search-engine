# Copyright 2026 Akretion (http://www.akretion.com).
# @author Florian Mounier <florian.mounier@akretion.com>
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

from odoo import models


class UrlUrl(models.Model):
    _inherit = "url.url"

    def _get_all_referential(self):
        return super()._get_all_referential() + [
            (f"{backend._name},{backend.id}", f"{backend.name} SE")
            for backend in self.env["se.backend"].search([])
        ]
