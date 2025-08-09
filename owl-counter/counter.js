import { Component, useState, xml } from "@odoo/owl";

export class Counter extends Component {
  static template = xml/* xml */`
    <div>
      <h1>Counter: <t t-esc="state.count"/></h1>
      <button t-on-click="decrement">-</button>
      <button t-on-click="increment">+</button>
    </div>
  `;

  setup() {
    this.state = useState({ count: 0 });
  }

  increment() {
    this.state.count++;
  }

  decrement() {
    this.state.count--;
  }
}
