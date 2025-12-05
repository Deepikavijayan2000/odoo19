/** @odoo-module */

import { Component } from "@odoo/owl";
import { Dropdown } from "@web/core/dropdown/dropdown";
import { DropdownItem } from "@web/core/dropdown/dropdown_item";
import { usePos } from "@point_of_sale/app/hooks/pos_hook";
import { useService } from "@web/core/utils/hooks";

export class ProductLine extends Component {
    static template = "point_of_sale.ProductLine";
    static components = { Dropdown, DropdownItem };
    static props = [
        "close",
        "product",
        "isSelected",
        "onClickEdit",
        "onClickSelect",
    ];

    setup() {
        this.pos = usePos();
        this.ui = useService("ui");
    }
}
