mport { Dialog } from "@web/core/dialog/dialog";
import { Component, useState } from "@odoo/owl";
export class WeatherPopup extends Component {
    static template = "pos_custom_popup.InfoPopup";
    static components = { Dialog };
    setup() {
        this.pos = usePos();
            const currentOrder = this.pos.getOrder();
            const currentPartner = currentOrder.getPartner()
    }
    async confirm() {
        this.props.close();
    }
    async willStart() {
    const data = await this.orm.call(
            "custom.weather",
            "get_weather",
            []
        );
        this.state = useState({
            weather : data,
        });

    }

}