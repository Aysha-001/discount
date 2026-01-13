{
    "name": "Sale Discount Approval",
    "version": "1.0",
    "summary": "Approve large discounts in Sale Orders",
    "description": "Adds discount approval workflow for Sale Orders > 10%",
    "depends": ["sale"],
    "data": [
        "views/sale_order_views.xml",
        "views/sale_report_views.xml",
        "views/menus.xml"
    ],
     'installable': True,
     'application': True,
}