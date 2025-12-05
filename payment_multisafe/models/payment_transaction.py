# Part of Odoo. See LICENSE file for full copyright and licensing details.

# from werkzeug.urls import url_decode, url_parse

from odoo import  api, models
from odoo.tools.translate import _
from odoo.exceptions import ValidationError
from odoo.tools import urls

from odoo.addons.payment.const import CURRENCY_MINOR_UNITS
from odoo.addons.payment.logging import get_payment_logger
from ...payment_multisafe import const
from ...payment_multisafe.controller.main import MultisafeController

_logger = get_payment_logger(__name__)


class PaymentTransaction(models.Model):
    _inherit = 'payment.transaction'

    def _get_specific_rendering_values(self, processing_values):
        """ Override of payment to return Mollie-specific rendering values.

        Note: self.ensure_one() from `_get_processing_values`

        :param dict processing_values: The generic and specific processing values of the transaction
        :return: The dict of provider-specific rendering values
        :rtype: dict
        """
        if self.provider_code != 'multisafe':
            return super()._get_specific_rendering_values(processing_values)

        payload = self._multisafe_prepare_payment_request_payload()
        try:
            payment_data = self.provider_id._send_api_request('POST', 'orders', json=payload)
            print("payment data",payment_data)
        except ValidationError as error:
            self._set_error(str(error))
            return {}

        # The provider reference is set now to allow fetching the payment status after redirection
        self.provider_reference =payment_data.get('data', {}).get('order_id')

        print("self.provider_reference",self.provider_reference)

        # Extract the checkout URL from the payment data and add it with its query parameters to the
        # rendering values. Passing the query parameters separately is necessary to prevent them
        # from being stripped off when redirecting the user to the checkout URL, which can happen
        # when only one payment method is enabled on Mollie and query parameters are provided.
        checkout_url = payment_data.get('data', {}).get('payment_url')
        # parsed_url = url_parse(checkout_url)payment_data.get('data', {}).get('order_id')
        # url_params = url_decode(parsed_url.query)
        return {'api_url': checkout_url, 'url_params': {}}

    def _multisafe_prepare_payment_request_payload(self):
        """ Create the payload for the payment request based on the transaction values.

        :return: The request payload
        :rtype: dict
        """
        user_lang = self.env.context.get('lang')
        base_url = self.provider_id.get_base_url()
        redirect_url = urls.urljoin(base_url, MultisafeController._return_url)
        webhook_url = urls.urljoin(base_url, MultisafeController._webhook_url)
        cancel_url = urls.urljoin(base_url, MultisafeController._cancel_url)
        decimal_places = CURRENCY_MINOR_UNITS.get(
            self.currency_id.name, self.currency_id.decimal_places
        )
        print("webhook_url",webhook_url)

        return {
            "type": "redirect",
            "order_id": self.reference,
            "currency": self.currency_id.name,
            "amount": int(self.amount * 100),
            "description": f"Payment for {self.reference}",
            "payment_options": {
                "notification_url":webhook_url,
                "redirect_url": redirect_url,
                "cancel_url" : cancel_url,
            },
        }

    @api.model
    def _extract_reference(self, provider_code, payment_data):
        """Override of `payment` to extract the reference from the payment data."""
        if provider_code != 'multisafe':
            return super()._extract_reference(provider_code, payment_data)
        return payment_data.get('data', {}).get('order_id')


    def _extract_amount_data(self, payment_data):
        """Override of `payment` to extract the amount and currency from the payment data."""
        if self.provider_code != 'multisafe':
            return super()._extract_amount_data(payment_data)
        print("payment data amount",payment_data)
        amount_data = payment_data.get('amount') / 100
        print(amount_data)

        currency_code = payment_data.get('currency')
        return {
            'amount': float(amount_data),
            'currency_code': currency_code,
        }

    def _apply_updates(self, payment_data):
        """Override of `payment` to update the transaction based on the payment data."""
        if self.provider_code != 'multisafe':
            return super()._apply_updates(payment_data)

        # Update the payment method.
        payment_method_type = payment_data.get('method', '')
        if payment_method_type == 'creditcard':
            payment_method_type = payment_data.get('details', {}).get('cardLabel', '').lower()
        payment_method = self.env['payment.method']._get_from_code(
            payment_method_type, mapping=const.PAYMENT_METHODS_MAPPING
        )
        self.payment_method_id = payment_method or self.payment_method_id

        # Update the payment state.
        payment_status = payment_data.get('status')
        print(payment_status)
        if payment_status in ('pending', 'open'):
            self._set_pending()
        elif payment_status == 'authorized':
            self._set_authorized()
        elif payment_status == 'completed':
            self._set_done()
        elif payment_status in ['uncleared', 'declined', 'error']:
            self._set_canceled(_("Cancelled payment with status: %s", payment_status))
        else:
            _logger.info(
                "Received data with invalid payment status (%s) for transaction %s.",
                payment_status, self.reference
            )
            self._set_error(_("Received data with invalid payment status: %s.", payment_status))
