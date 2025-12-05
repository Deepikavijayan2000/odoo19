import { Navbar } from "@point_of_sale/app/components/navbar/navbar";
import { patch } from "@web/core/utils/patch";
import { useService } from "@web/core/utils/hooks";
import { makeAwaitable } from "@point_of_sale/app/utils/make_awaitable_dialog";
import { ProductList } from "@pos_advanced_list/app/screens/product_list/product_list";

patch(Navbar.prototype, {
    setup(){
         super.setup(...arguments);
         this.action = useService("action");
         console.log("this",this)
            },

    async showproductlist(){
         const payload = await makeAwaitable(this.dialog, ProductList, {
                product: null,
        });
         console.log("payload",payload)
         return payload || false;
    },
});
