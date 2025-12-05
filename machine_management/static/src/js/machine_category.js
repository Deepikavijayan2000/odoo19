/** @odoo-module */
import { renderToElement } from "@web/core/utils/render";
import publicWidget from "@web/legacy/js/public/public_widget";
import { rpc } from "@web/core/network/rpc";
publicWidget.registry.get_product = publicWidget.Widget.extend({
    selector : '.s_machine_snippets',
    async willStart() {
        const result = await rpc('/machines', {});
        console.log("result",result)

        if(result){
            this.$target.empty().html(renderToElement('dynamic_snippet.machine_data', {result: result}))
        }
    },
});
