# ConfiguredVisualFactoryT Constructor (TypeIdentifier, TypeIdentifier, VisualCategory, ExtensionIcon, LicensedFunction)

| ConfiguredVisualFactoryT Constructor (TypeIdentifier, TypeIdentifier, VisualCategory, ExtensionIcon, LicensedFunction) | Spotfire 15.1 API Reference |
| --- | --- |
Initializes a new instance of the[ConfiguredVisualFactoryT](T_Spotfire_Dxp_Application_Extension_ConfiguredVisualFactory_1.md)class.Namespace:[Spotfire.Dxp.Application.Extension](N_Spotfire_Dxp_Application_Extension.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public ConfiguredVisualFactory( TypeIdentifier baseTypeId, TypeIdentifier typeId, VisualCategory visualCategory, ExtensionIcon icon, LicensedFunction requiredLicense = null )
```

##### Parameters
baseTypeIdType:[Spotfire.Dxp.Framework.DocumentModelTypeIdentifier](T_Spotfire_Dxp_Framework_DocumentModel_TypeIdentifier.md)The type identifier of the existing visual.typeIdType:[Spotfire.Dxp.Framework.DocumentModelTypeIdentifier](T_Spotfire_Dxp_Framework_DocumentModel_TypeIdentifier.md)The new visual type identifier.visualCategoryType:[Spotfire.Dxp.Application.ExtensionVisualCategory](T_Spotfire_Dxp_Application_Extension_VisualCategory.md)The visual category.iconType:[Spotfire.Dxp.Application.ExtensionExtensionIcon](T_Spotfire_Dxp_Application_Extension_ExtensionIcon.md)The icon. Can benull.requiredLicense(Optional)Type:[Spotfire.Dxp.Framework.LicenseLicensedFunction](T_Spotfire_Dxp_Framework_License_LicensedFunction.md)The required license. Can benullwhich means the visual is always enabled.
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5
## See Also

---

##### Reference
[ConfiguredVisualFactoryT Class](T_Spotfire_Dxp_Application_Extension_ConfiguredVisualFactory_1.md)ConfiguredVisualFactoryT Overload[Spotfire.Dxp.Application.Extension Namespace](N_Spotfire_Dxp_Application_Extension.md)