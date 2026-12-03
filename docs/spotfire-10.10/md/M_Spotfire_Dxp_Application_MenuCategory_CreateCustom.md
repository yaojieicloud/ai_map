# MenuCategoryCreateCustom Method

| MenuCategoryCreateCustom Method | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Creates a custom menu category that is added as a new menu item in the toolbar.

            The path parameter specifies a menu path, where the first element is added as a top level menu item to the toolbar.

            The tool is added as a child to the last part of the path.Namespace:[Spotfire.Dxp.Application](N_Spotfire_Dxp_Application.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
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
Supported in: 10.10
## See Also

---

##### Reference
[MenuCategory Class](T_Spotfire_Dxp_Application_MenuCategory.md)[Spotfire.Dxp.Application Namespace](N_Spotfire_Dxp_Application.md)