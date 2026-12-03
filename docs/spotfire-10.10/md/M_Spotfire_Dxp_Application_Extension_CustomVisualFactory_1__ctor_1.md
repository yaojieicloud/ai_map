# CustomVisualFactoryT Constructor (CustomTypeIdentifier, VisualCategory, Image, LicensedFunction)

| CustomVisualFactoryT Constructor (CustomTypeIdentifier, VisualCategory, Image, LicensedFunction) | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Initializes a new instance of the[CustomVisualFactoryT](T_Spotfire_Dxp_Application_Extension_CustomVisualFactory_1.md)class.Namespace:[Spotfire.Dxp.Application.Extension](N_Spotfire_Dxp_Application_Extension.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public CustomVisualFactory( CustomTypeIdentifier typeId, VisualCategory visualCategory, Image image, LicensedFunction requiredLicense )
```

##### Parameters
typeIdType:[Spotfire.Dxp.Application.ExtensionCustomTypeIdentifier](T_Spotfire_Dxp_Application_Extension_CustomTypeIdentifier.md)The visual type identifier.visualCategoryType:[Spotfire.Dxp.Application.ExtensionVisualCategory](T_Spotfire_Dxp_Application_Extension_VisualCategory.md)The visual category.imageType:System.DrawingImageImage to use in menus and toolbars. If this parameter isnull, the visual will show up in menus, but not in toolbars.requiredLicenseType:[Spotfire.Dxp.Framework.LicenseLicensedFunction](T_Spotfire_Dxp_Framework_License_LicensedFunction.md)The required license. Can benullwhich means the visual is always enabled.
## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[CustomVisualFactoryT Class](T_Spotfire_Dxp_Application_Extension_CustomVisualFactory_1.md)CustomVisualFactoryT Overload[Spotfire.Dxp.Application.Extension Namespace](N_Spotfire_Dxp_Application_Extension.md)