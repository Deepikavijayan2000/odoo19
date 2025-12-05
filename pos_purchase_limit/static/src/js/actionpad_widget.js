import { useService } from "@web/core/utils/hooks";
import { patch } from "@web/core/utils/patch";
import { PosStore } from "@point_of_sale/app/services/pos_store";
import { AlertDialog } from "@web/core/confirmation_dialog/confirmation_dialog";
import { usePos } from "@point_of_sale/app/hooks/pos_hook";
import { _t } from "@web/core/l10n/translation";
import { ask, makeAwaitable } from "@point_of_sale/app/utils/make_awaitable_dialog";
import { InfoPopup } from "@pos_purchase_limit/overrides/components/customer_popup/customer_popup";
import { PurchasePopup } from "@pos_purchase_limit/overrides/components/purchase_limit_popup/purchase_limit_popup";
console.log("PurchasePopup",PurchasePopup)
patch(PosStore.prototype,{
   setup() {
        super.setup(...arguments);
//        this.popup = useService("popup")
//        console.log("popup",this.popup)
         },
    async pay(){
            const currentOrder = this.getOrder();
            const currentPartner = currentOrder.getPartner()
//             console.log("Pay",currentOrder.taxTotals.total_amount)
            if (!currentOrder.getPartner()){
            const confirmed = await this.dialog.add(InfoPopup, {
                title: _t("Customer needed"),
            });

        } else {

                  if(currentPartner.is_active_purchase_limit && currentOrder.taxTotals.total_amount > currentPartner.purchase_limit){
                   await this.dialog.add(PurchasePopup, {
                 title: _t("Limit exceeded"),
                 body: _t("The total amount is $ %s's and the customer- %s 's purchase limit is $ %s.Please reduce the order amount to continue.",currentOrder.taxTotals.total_amount,currentPartner.name,currentPartner.purchase_limit,),
            });
                  }
                else{
                return super.pay(...arguments);}

        }
   }

});