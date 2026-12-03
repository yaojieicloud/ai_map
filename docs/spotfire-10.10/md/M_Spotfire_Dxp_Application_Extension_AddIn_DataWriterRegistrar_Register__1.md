# AddInDataWriterRegistrarRegisterT Method (CustomTypeIdentifier, LicensedFunction, SupportedFileExtension)

| AddInDataWriterRegistrarRegisterT Method (CustomTypeIdentifier, LicensedFunction, SupportedFileExtension) | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Registers a new data writer.Namespace:[Spotfire.Dxp.Application.Extension](N_Spotfire_Dxp_Application_Extension.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public void Register<T>( CustomTypeIdentifier typeId, LicensedFunction requiredLicense, SupportedFileExtension supportedFileExtension ) where T : new(), CustomDataWriter
```

##### Parameters
typeIdType:[Spotfire.Dxp.Application.ExtensionCustomTypeIdentifier](T_Spotfire_Dxp_Application_Extension_CustomTypeIdentifier.md)The data writer type identifier.requiredLicenseType:[Spotfire.Dxp.Framework.LicenseLicensedFunction](T_Spotfire_Dxp_Framework_License_LicensedFunction.md)The required license. Can benull.supportedFileExtensionType:[Spotfire.Dxp.Framework.PersistenceSupportedFileExtension](T_Spotfire_Dxp_Framework_Persistence_SupportedFileExtension.md)The supported file extension.
##### Type Parameters
T
## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[AddInDataWriterRegistrar Class](T_Spotfire_Dxp_Application_Extension_AddIn_DataWriterRegistrar.md)Register Overload[Spotfire.Dxp.Application.Extension Namespace](N_Spotfire_Dxp_Application_Extension.md)