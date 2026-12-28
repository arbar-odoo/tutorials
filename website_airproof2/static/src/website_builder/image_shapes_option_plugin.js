import { Plugin } from "@html_editor/plugin";
import { registry } from "@web/core/registry";
import { _t } from "@web/core/l10n/translation";

class Airproof2ImageShapesPlugin extends Plugin {
    static id = "airproof2ImageShapes";
    resources = {
        image_shape_groups_providers: () => ({
            basic: {
                subgroups: {
                    airproof: {
                        label: _t("Airproof"),
                        shapes: {
                            "website_airproof2/duo/01": { selectLabel: _t("Airproof Duo"), transform: false },
                        },
                    },
                },
            },
        }),
    };
}

registry.category("website-plugins").add(Airproof2ImageShapesPlugin.id, Airproof2ImageShapesPlugin);
