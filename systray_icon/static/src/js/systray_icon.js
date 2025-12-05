/** @odoo-module **/
import { registry } from "@web/core/registry";
import { useService } from "@web/core/utils/hooks";
import { Component, useState } from "@odoo/owl";
import { Dropdown } from "@web/core/dropdown/dropdown";

class SystrayIcon extends Component {
    setup() {
        super.setup();
        this.orm = useService("orm");


        this.state = useState({
            loaded: false,
        });
    }

    async _openWeatherModel() {
        const result = await this.orm.call(
            "custom.weather",
            "get_weather",
            []
        );
        console.log("Weather result:", result);
        const iconCode = result.weather[0].icon;
        const iconUrl = ""


        this.state.weather = {
            temp: (result.main.temp - 273.15).toFixed(2),
            temp_day: (result.main.temp_min - 273.15).toFixed(2),
            temp_night: (result.main.temp_max - 273.15).toFixed(2),
            icon: iconCode,
            data : result,
            date: new Date().toDateString(),
        last_update: new Date().toLocaleString()
        };
        this.state.loaded = true;
    }
}
   SystrayIcon.template = "systray_icon";
   export const systrayItem = { Component: SystrayIcon,};
   SystrayIcon.components = {Dropdown};
   registry.category("systray").add("SystrayIcon", systrayItem, { sequence: 20 });
