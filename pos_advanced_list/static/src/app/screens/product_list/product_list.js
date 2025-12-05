/** @odoo-module */

import { Component, useEffect, useState } from "@odoo/owl";
import { Dialog } from "@web/core/dialog/dialog";
import { usePos } from "@point_of_sale/app/hooks/pos_hook";
import { useChildRef, useService } from "@web/core/utils/hooks";
import { Input } from "@point_of_sale/app/components/inputs/input/input";
import { ProductLine } from "@pos_advanced_list/app/screens/product_list/product_line/product_line";
import { debounce } from "@web/core/utils/timing";
import { normalize } from "@web/core/l10n/utils";
import { ProductPopup } from "@pos_advanced_list/overrides/components/product_popup/product_popup";


export class ProductList extends Component {
    static components = { ProductLine, Dialog, Input };
    static template = "point_of_sale.ProductList";

    static props = {
        product: { optional: true },
        getPayload: { type: Function },
        close: { type: Function },
    };

    setup() {
        this.pos = usePos();
        this.ui = useService("ui");
        this.dialog = useService("dialog");

        this.modalRef = useChildRef();
        this.modalContent = null;

        this.state = useState({
            initialProducts: this.pos.models["product.product"].getAll(),
            loadedProducts: [],
            query: "",
            loading: false,
        });
        console.log("this.state",this.state)

        this.loadedProductIds = new Set(this.state.initialProducts.map((p) => p.id));

        this.onScroll = debounce(this.onScroll.bind(this), 200);

        useEffect(
            () => {
                if (this.state.loading || !this.modalRef.el) return;
                if (!this.modalContent)
                    this.modalContent = this.modalRef.el.querySelector(".modal-body");

                const scrollMethod = this.onScroll.bind(this);
                this.modalContent.addEventListener("scroll", scrollMethod);

                return () =>
                    this.modalContent.removeEventListener("scroll", scrollMethod);
            },
            () => [this.modalRef.el]
        );
    }

    get globalState() {
        return this.pos.screenState.productList;
    }

    onScroll() {
        if (this.state.loading || !this.modalContent) return;
        const height = this.modalContent.offsetHeight;
        const scrollTop = this.modalContent.scrollTop;
        const scrollHeight = this.modalContent.scrollHeight;
        if (scrollTop + height >= scrollHeight * 0.8) {
//            this.getNewProducts();
        }
    }

    clickProduct(product) {
        this.props.getPayload(product);
        this.props.close();
    }

    getProducts(products) {
        const q = normalize(this.state.query?.trim() || "");

        if (!q) return products.slice(0, 500);

        return products.filter((p) =>
            normalize(p.searchString).includes(q)
        );
    }
    openPopup() {
    console.log('this.dialog',this)
//    this.dialog.add(ProductPopup, {
//        product,
//        save: () => this.reloadProducts(),
//        close: () => {},
//    }
}
}