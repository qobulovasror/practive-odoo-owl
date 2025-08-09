{
  "name": "Custom Todo",
  "version": "1.0",
  "depends": ["base"],
  "author": "Asror",
  "category": "Tools",
  "description": "A custom module to manage a simple todo list.",
  "website": "https://www.example.com",
  "data": [
    "views/todo_view.xml",
    "views/todo_menu.xml",
    "security/ir.model.access.csv"
  ],
  "assets": {
    "web.assets_backend": [
      "/custom_todo/static/src/js/todo_controller.js",
      "/custom_todo/static/src/css/todo_style.css",
      "/custom_todo/static/src/img/todo_icon.png"
    ],
  },
  "installable": True,
  "application": True,
  "auto_install": False,
  "license": "AGPL-3",
}