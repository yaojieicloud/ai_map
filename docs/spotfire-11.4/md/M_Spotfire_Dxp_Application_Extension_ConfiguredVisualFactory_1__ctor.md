# ConfiguredVisualFactoryT Constructor

| ConfiguredVisualFactoryT Constructor | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Initializes a new instance of the[T:CustomPlotFactory<T>]class.Namespace:[Spotfire.Dxp.Application.Extension](N_Spotfire_Dxp_Application_Extension.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
public ConfiguredVisualFactory( TypeIdentifier baseTypeId, TypeIdentifier typeId, VisualCategory visualCategory, Image image, LicensedFunction requiredLicense )
```

##### Parameters
baseTypeIdType:[Spotfire.Dxp.Framework.DocumentModelTypeIdentifier](T_Spotfire_Dxp_Framework_DocumentModel_TypeIdentifier.md)The type identifier of the existing visual.typeIdType:[Spotfire.Dxp.Framework.DocumentModelTypeIdentifier](T_Spotfire_Dxp_Framework_DocumentModel_TypeIdentifier.md)The new visual type identifier.visualCategoryType:[Spotfire.Dxp.Application.ExtensionVisualCategory](T_Spotfire_Dxp_Application_Extension_VisualCategory.md)The visual category.imageType:System.DrawingImageThe image. Can benull.requiredLicenseType:[Spotfire.Dxp.Framework.LicenseLicensedFunction](T_Spotfire_Dxp_Framework_License_LicensedFunction.md)The required license. Can benullwhich means the visual is always enabled.
## Version Information

---

##### 
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[ConfiguredVisualFactoryT Class](T_Spotfire_Dxp_Application_Extension_ConfiguredVisualFactory_1.md)[Spotfire.Dxp.Application.Extension Namespace](N_Spotfire_Dxp_Application_Extension.md)