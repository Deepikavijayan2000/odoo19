from . import models
from . import controller
from . import const


from odoo.addons.payment import setup_provider, reset_payment_provider


def post_init_hook(env):
    setup_provider(env, 'multisafe')


def uninstall_hook(env):
    reset_payment_provider(env, 'multisafe')