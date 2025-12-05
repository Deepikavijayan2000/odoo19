/** @odoo-module **/
import { renderToElement } from "@web/core/utils/render";
import publicWidget from "@web/legacy/js/public/public_widget";
import { rpc } from "@web/core/network/rpc";

export function _chunk(array, size) {
//    console.log("Array",array.machine)
    const result = [];
    for (let i = 0; i < array.machine.length ; i += size) {
        result.push(array.machine.slice(i, i + size));
    }
    return result;
}
publicWidget.registry.get_product_tab = publicWidget.Widget.extend({
    selector: '.s_machine_carousel_snippets',

    async willStart() {
        this.result = await rpc('/dynamic_machines', {});
    },
    start: function () {
    const refEl = this.$el.find("#top_machines_carousel")
    const { result } = this
    const chunkData = _chunk(result, 4)
    chunkData[0].is_active = true
    var number = Date.now();
    console.log(chunkData)
    console.log(number)
    refEl.html(renderToElement('dynamic_carousel_snippets.machine_data', { result:this.result, chunkData:chunkData, number:number }));

}
});