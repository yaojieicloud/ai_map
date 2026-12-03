# CustomToolTContext Constructor (String, LicensedFunction, MenuCategory, Image)

| CustomToolTContext Constructor (String, LicensedFunction, MenuCategory, Image) | Spotfire 15.1 API Reference |
| --- | --- |

Note: This API is now obsolete.
Initializes a new instance of the[CustomToolTContext](T_Spotfire_Dxp_Application_Extension_CustomTool_1.md)class.Namespace:[Spotfire.Dxp.Application.Extension](N_Spotfire_Dxp_Application_Extension.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
[ObsoleteAttribute("This API will not work on Linux. Please use ctor with ExtensionIcon instead.")] protected CustomTool( string menuText, LicensedFunction requiredLicense, MenuCategory menuCategory, Image image )
```

##### Parameters
menuTextType:SystemStringThe text shown on menus.requiredLicenseType:[Spotfire.Dxp.Framework.LicenseLicensedFunction](T_Spotfire_Dxp_Framework_License_LicensedFunction.md)The required license. Can benull.menuCategoryType:[Spotfire.Dxp.ApplicationMenuCategory](T_Spotfire_Dxp_Application_MenuCategory.md)The menu category of this tool.imageType:System.DrawingImageThe image used as icon in the menu, may be null.
## Version Information

---

##### 
Supported in: 12.4, 12.3, 12.2, 12.1Obsolete (compiler warning) in 15.1Obsolete (compiler warning) in 15.0Obsolete (compiler warning) in 14.8Obsolete (compiler warning) in 14.7Obsolete (compiler warning) in 14.6Obsolete (compiler warning) in 14.5Obsolete (compiler warning) in 14.4Obsolete (compiler warning) in 14.3Obsolete (compiler warning) in 14.2Obsolete (compiler warning) in 14.1Obsolete (compiler warning) in 14.0Obsolete (compiler warning) in 12.5
## See Also

---

##### Reference
[CustomToolTContext Class](T_Spotfire_Dxp_Application_Extension_CustomTool_1.md)CustomToolTContext Overload[Spotfire.Dxp.Application.Extension Namespace](N_Spotfire_Dxp_Application_Extension.md)