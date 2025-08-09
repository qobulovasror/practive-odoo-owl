/** @odoo-module **/

import { Component, onWillStart, useState } from "@odoo/owl";
import { registry } from "@web/core/registry";

class HelloWorld extends Component {
    setup() {
        this.state = useState({ message: "Hello, OWL World!" });
    }
}

HelloWorld.template = "owl_hello_world.HelloWorld";

registry.category("actions").add("owl_hello_world.action", HelloWorld);
