# Part of Odoo. See LICENSE file for full copyright and licensing details.

import pprint

from odoo import http
from odoo.exceptions import ValidationError
from odoo.http import request

from odoo.addons.payment.logging import get_payment_logger


_logger = get_payment_logger(__name__)


class MultisafeController(http.Controller):
    _return_url = '/payment/multisafe/return'
    _webhook_url = '/payment/multisafe/webhook'
    _cancel_url = '/payment/multisafe/cancel'

    @http.route(
        _return_url, type='http', auth='public', methods=['GET', 'POST'], csrf=False,
        save_session=False
    )
    def multisafe_return_from_checkout(self, **data):
        """Process the payment data sent by MultiSafePay after redirection from checkout.
        The route is flagged with `save_session=False` to prevent Odoo from assigning a new session
        to the user if they are redirected to this route with a POST request. Indeed, as the session
        cookie is created without a `SameSite` attribute, some browsers that don't implement the
        recommended default `SameSite=Lax` behavior will not include the cookie in the redirection
        request from the payment provider to Odoo. As the redirection to the '/payment/status' page
        will satisfy any specification of the `SameSite` attribute, the session of the user will be
        retrieved and with it the transaction which will be immediately post-processed.

        :param dict data: The payment data (only `id`) and the transaction reference (`ref`)
                          embedded in the return URL.
        """
        print("multisafe_return_from_checkout")
        _logger.info("handling redirection from Multisafe with data:\n%s", pprint.pformat(data))
        self._verify_and_process(data)
        print("self._verify_and_process(data)",self._verify_and_process(data))
        return request.redirect('/payment/status')

    @http.route(_cancel_url, type='http', auth='public', csrf=False)
    def multisafe_cancel(self, **post):
        print("cancel")
        _logger.info("MultiSafepay cancel: %s", post)
        return request.redirect('/payment/status?status=cancel')

    @http.route(_webhook_url, type='http', auth='public', methods=['POST'], csrf=False)
    def multisafe_webhook(self, **data):
        """Process the payment data sent by MultiSafePay to the webhook.

        :param dict data: The payment data (only `id`) and the transaction reference (`ref`)
                          embedded in the return URL
        :return: An empty string to acknowledge the notification
        :rtype: str
        """
        print("multisafe_webhook")
        _logger.info("notification received from Multisafe with data:\n%s", pprint.pformat(data))
        self._verify_and_process(data)
        return ''  # Acknowledge the notification

    @staticmethod
    def _verify_and_process(data):
        reference = data.get("transactionid")
        print("reference",reference)
        tx_sudo = request.env['payment.transaction'].sudo().search([
            ('reference', '=', reference),
            ('provider_code', '=', 'multisafe')
        ])
        print("tx_sudo", tx_sudo)
        if not tx_sudo:
            return
        try:
            verified_data = tx_sudo.provider_id._send_api_request(
                "GET",
                f"orders/{tx_sudo.provider_reference}"
            )
            print("verified data",verified_data)
        except ValidationError:
            _logger.error("Unable to process the payment data")
        else:
            tx_sudo._process('multisafe', verified_data.get("data", {}))