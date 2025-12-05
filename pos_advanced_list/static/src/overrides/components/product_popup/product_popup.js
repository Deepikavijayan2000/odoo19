/** @odoo-module **/

import { Component, useState } from "@odoo/owl";
import { Dialog } from "@web/core/dialog/dialog";
import { useService } from "@web/core/utils/hooks";

export class ProductPopup extends Component {
    static template = "point_of_sale.ProductPopup";
    static components = { Dialog };

    static props = {
        close: Function,
        product: { optional: true },
        save: Function,
    };
    setup() {
        this.state = useState({
            name: this.props.product?.name || "",
            price: this.props.product?.lst_price || "",
            barcode: this.props.product?.barcode || "",
            default_code: this.props.product?.default_code || "",
        });
    }


}