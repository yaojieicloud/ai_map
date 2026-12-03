# CustomVisualFactoryT Constructor (CustomTypeIdentifier, VisualCategory, Image, LicensedFunction)

| CustomVisualFactoryT Constructor (CustomTypeIdentifier, VisualCategory, Image, LicensedFunction) | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Initializes a new instance of the[CustomVisualFactoryT](T_Spotfire_Dxp_Application_Extension_CustomVisualFactory_1.md)class.Namespace:[Spotfire.Dxp.Application.Extension](N_Spotfire_Dxp_Application_Extension.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[CustomVisualFactoryT Class](T_Spotfire_Dxp_Application_Extension_CustomVisualFactory_1.md)CustomVisualFactoryT Overload[Spotfire.Dxp.Application.Extension Namespace](N_Spotfire_Dxp_Application_Extension.md)