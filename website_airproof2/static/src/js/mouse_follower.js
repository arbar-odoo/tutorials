import { Interaction } from "@web/public/interaction";
import { registry } from "@web/core/registry";

export class MouseFollower extends Interaction {
    static selector = "#wrapwrap";
    dynamicContent = {
        _root: { "t-on-mousemove": this.onMouseMove },
    };

    start() {
        this.follower = document.createElement("div");
        this.follower.className =
            "x_mouse_follower o_not_editable position-fixed rounded-circle bg-o-color-1 opacity-50 translate-middle pe-none";
        this.insert(this.follower, this.el);
    }

    onMouseMove(ev) {
        this.follower.style.left = `${ev.clientX}px`;
        this.follower.style.top = `${ev.clientY}px`;
    }
}

registry.category("public.interactions").add("website_airproof2.mouse_follower", MouseFollower);
