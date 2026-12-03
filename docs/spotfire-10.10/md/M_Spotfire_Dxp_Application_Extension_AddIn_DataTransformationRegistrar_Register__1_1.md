# AddInDataTransformationRegistrarRegisterT Method (CustomTypeIdentifier, LicensedFunction)

| AddInDataTransformationRegistrarRegisterT Method (CustomTypeIdentifier, LicensedFunction) | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Registers a new data source.Namespace:[Spotfire.Dxp.Application.Extension](N_Spotfire_Dxp_Application_Extension.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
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
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[AddInDataTransformationRegistrar Class](T_Spotfire_Dxp_Application_Extension_AddIn_DataTransformationRegistrar.md)Register Overload[Spotfire.Dxp.Application.Extension Namespace](N_Spotfire_Dxp_Application_Extension.md)