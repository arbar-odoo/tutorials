import { patch } from "@web/core/utils/patch";
import { ColorPickerGradientTab } from "@html_editor/components/color_picker/tabs/gradient/color_picker_gradient_tab";

patch(ColorPickerGradientTab.prototype, {
    setup() {
        super.setup();
        this.DEFAULT_GRADIENT_COLORS = [
            ...this.DEFAULT_GRADIENT_COLORS,
            "linear-gradient(0deg, rgb(41, 128, 187) 0%, rgb(11, 142, 230) 100%)",
        ];
    },
});
