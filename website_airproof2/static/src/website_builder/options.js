import { Plugin } from "@html_editor/plugin";
import { registry } from "@web/core/registry";
import { HeaderTemplateChoice } from "@website/builder/plugins/options/header/header_template_option";

class Airproof2HeaderPlugin extends Plugin {
    static id = "airproof2Header";
    resources = {
        header_templates_providers: [
            () => [
                {
                    key: "airproof2",
                    Component: HeaderTemplateChoice,
                    props: {
                        id: "header_airproof2_opt",
                        title: "Airproof2",
                        varName: "airproof2",
                        views: ["website_airproof2.header"],
                        imgSrc: "/website_airproof2/static/src/img/wbuilder/template-header-opt.svg",
                        menuShadowClass: "shadow-sm",
                    },
                },
            ],
        ],
    };
}

registry.category("website-plugins").add(Airproof2HeaderPlugin.id, Airproof2HeaderPlugin);

// Footer choice in the Website Builder
import { FooterTemplateChoice } from "@website/builder/plugins/options/footer_template_option";

class Airproof2FooterPlugin extends Plugin {
    static id = "airproof2Footer";
    resources = {
        footer_templates_providers: [
            () => [
                {
                    key: "airproof2",
                    Component: FooterTemplateChoice,
                    props: {
                        title: "Airproof2",
                        view: "website_airproof2.footer",
                        varName: "airproof2",
                        imgSrc: "/website_airproof2/static/src/img/wbuilder/template-footer-opt.svg",
                    },
                },
            ],
        ],
    };
}

registry.category("website-plugins").add(Airproof2FooterPlugin.id, Airproof2FooterPlugin);

// Bubble options of the slider
import { BaseOptionComponent } from "@html_builder/core/base_option_component";

class Airproof2BubbleOption extends BaseOptionComponent {
    static id = "airproof2_bubble_option";
    static template = "website_airproof2.BubbleOption";
}

registry.category("website-options").add(Airproof2BubbleOption.id, Airproof2BubbleOption);
