# AddInDataTransformationRegistrarRegisterT Method (CustomTypeIdentifier, LicensedFunction)

| AddInDataTransformationRegistrarRegisterT Method (CustomTypeIdentifier, LicensedFunction) | Spotfire 15.1 API Reference |
| --- | --- |
Registers a new data source.Namespace:[Spotfire.Dxp.Application.Extension](N_Spotfire_Dxp_Application_Extension.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public void Register<T>( CustomTypeIdentifier typeId, LicensedFunction requiredLicense ) where T : new(), CustomDataTransformation
```

##### Parameters
typeIdType:[Spotfire.Dxp.Application.ExtensionCustomTypeIdentifier](T_Spotfire_Dxp_Application_Extension_CustomTypeIdentifier.md)The data transformation type identifier.requiredLicenseType:[Spotfire.Dxp.Framework.LicenseLicensedFunction](T_Spotfire_Dxp_Framework_License_LicensedFunction.md)The required license. Can benull.
##### Type Parameters
T
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[AddInDataTransformationRegistrar Class](T_Spotfire_Dxp_Application_Extension_AddIn_DataTransformationRegistrar.md)Register Overload[Spotfire.Dxp.Application.Extension Namespace](N_Spotfire_Dxp_Application_Extension.md)