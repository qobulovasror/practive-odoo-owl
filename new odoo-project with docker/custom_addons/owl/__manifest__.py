{
  "name": "Owl Custom Addons",
  "version": "1.0",
  "summary": "Custom Addons for Owl",
  "description": "This module contains custom addons for Owl framework.",
  "category": "Tools",
  "author": "Asror Qobulov",
  "website": "https://www.example.com",
  "license": "AGPL-3",
  "depends": ["base"],
  "data": [
    "security/ir.module.access.csv",
    "views/owl_action.xml",
  ],
  "installable": True,
  "application": True,
  "assets": {
    "web.assets_backend": [
      "owl/static/src/js/owl_custom.js",
      "owl/static/src/css/owl_custom.css",
    ],
  },
}