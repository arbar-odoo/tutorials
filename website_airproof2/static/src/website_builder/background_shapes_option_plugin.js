import { Plugin } from "@html_editor/plugin";
import { registry } from "@web/core/registry";
import { _t } from "@web/core/l10n/translation";

class Airproof2ShapesPlugin extends Plugin {
    static id = "airproof2Shapes";
    resources = {
        background_shape_groups_providers: () => ({
            basic: {
                subgroups: {
                    airproof: {
                        label: _t("Airproof"),
                        shapes: {
                            "illustration/airproof/waves": { selectLabel: _t("Airproof Waves") },
                        },
                    },
                },
            },
        }),
    };
}

registry.category("website-plugins").add(Airproof2ShapesPlugin.id, Airproof2ShapesPlugin);
