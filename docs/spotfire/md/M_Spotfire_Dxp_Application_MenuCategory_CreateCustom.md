# MenuCategoryCreateCustom Method

| MenuCategoryCreateCustom Method | Spotfire 15.1 API Reference |
| --- | --- |
Creates a custom menu category that is added as a new menu item in the toolbar.

            The path parameter specifies a menu path, where the first element is added as a top level menu item to the toolbar.

            The tool is added as a child to the last part of the path.Namespace:[Spotfire.Dxp.Application](N_Spotfire_Dxp_Application.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public static MenuCategory CreateCustom( params string[] path )
```

##### Parameters
pathType:SystemStringThe menu path.
##### Return Value
Type:[MenuCategory](T_Spotfire_Dxp_Application_MenuCategory.md)The custom menu category.
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[MenuCategory Class](T_Spotfire_Dxp_Application_MenuCategory.md)[Spotfire.Dxp.Application Namespace](N_Spotfire_Dxp_Application.md)