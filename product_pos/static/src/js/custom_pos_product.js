/** @odoo-module */
import { ProductCard } from "@point_of_sale/app/components/product_card/product_card";
import { patch } from "@web/core/utils/patch";
console.log("ppp")
patch(ProductCard.prototype,{
   setup() {
        super.setup(...arguments);
//         console.log("loo")
//        console.log(this)

        },

});
