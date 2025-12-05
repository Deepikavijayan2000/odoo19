# Part of Odoo. See LICENSE file for full copyright and licensing details.

from odoo import  api, fields, models,service
from odoo.exceptions import UserError
from odoo.tools import urls
import requests

from odoo.addons.payment.logging import get_payment_logger
from ...payment_multisafe import const


_logger = get_payment_logger(__name__)

class PaymentProvider(models.Model):
    _inherit = 'payment.provider'

    code = fields.Selection(selection_add=[('multisafe', 'MultiSafe Payment')],
                            ondelete={'multisafe': 'set default'})
    multisafepay_api_key = fields.Char(
        string="Multisafepay API Key",
        help="The Test or Live API Key depending on the configuration of the provider",
        required_if_provider='multisafe',
        copy=False,
        groups='base.group_system',
    )


    def _get_supported_currencies(self):
        """ Override of `payment` to return the supported currencies. """
        supported_currencies = super()._get_supported_currencies()
        if self.code == 'multisafe':
            supported_currencies = supported_currencies.filtered(
                lambda c: c.name in const.SUPPORTED_CURRENCIES
            )
        return supported_currencies

    # === CRUD METHODS === #

    def _get_default_payment_method_codes(self):
        """ Override of `payment` to return the default payment method codes. """
        self.ensure_one()

        if self.code != 'multisafe':
            return super()._get_default_payment_method_codes()
        return const.DEFAULT_PAYMENT_METHOD_CODES

    # === REQUEST HELPERS === #

    def _build_request_url(self, endpoint, **kwargs):
        if self.code != 'multisafe':
            return super()._build_request_url(endpoint, **kwargs)

        base = "https://testapi.multisafepay.com/v1/json/"
        endpoint = endpoint.lstrip("/")  # remove leading slash
        return base + endpoint
    def _build_request_headers(self, *args, **kwargs):
        """Override of `payment` to build the request headers."""
        if self.code != 'multisafe':
            return super()._build_request_headers(*args, **kwargs)

        odoo_version = service.common.exp_version()['server_version']
        module_version = self.env.ref('base.module_payment_multisafe').installed_version
        return {
            'Accept': 'application/json',
            'Authorization': f'Bearer {self.multisafepay_api_key}',
            'Content-Type': 'application/json',
            # See https://docs.mollie.com/integration-partners/user-agent-strings
            'User-Agent': f'Odoo/{odoo_version} MultisafeNativeOdoo/{module_version}',
        }

    def _parse_response_error(self, response):
        """Override of `payment` to parse the error message."""
        if self.code != 'multisafe':
            return super()._parse_response_error(response)

        return response.json().get('detail', '')
    def _send_api_request(self, method, endpoint, **kwargs):
        if self.code != 'multisafe':
            return super()._send_api_request(method, endpoint, **kwargs)

        url = self._build_request_url(endpoint)
        headers = self._build_request_headers()
        response = requests.request(method, url, headers=headers, timeout=20,
                                    **kwargs)
        response.raise_for_status()
        return response.json()



