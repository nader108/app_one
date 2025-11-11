{
    "name": "App one",
    "version": "18.0.1.0.0",
    "summary": "Short summary of the module",
    "description": """
Long description of the module.
Can be multi-line and explain features in detail.
""",
    "category":'Uncategorized',
    "author": "Nader_Nageh_E9",
    "depends": ["base"],
    "data": [
        "views/base_menu.xml" ,
        "views/property_view.xml" ,
        # XML/CSV files to load (views, security, data)
        "security/ir.model.access.csv",
        # "views/my_model_views.xml",
    ],
    "license": "LGPL-3",
    "installable": True,
    "application": True,

}
