/** @odoo-module */
import { Dialog } from "@web/core/dialog/dialog";
import { usePos } from "@point_of_sale/app/hooks/pos_hook";
import { Component, useState } from "@odoo/owl";
export class PurchasePopup extends Component {
    static template = "pos_purchase_limit_popup.InfoPopup";
    static components = { Dialog };
    setup() {
        this.pos = usePos();
        const currentOrder = this.pos.getOrder();
        const currentPartner = currentOrder.getPartner()
        console.log("this.pos",this)
        this.state = useState({
            customer: currentPartner.name,
            limit: currentPartner.purchase_limit,
            total:currentOrder.taxTotals.total_amount,
        });

    }
    async confirm() {
        this.props.close();
    }
}
