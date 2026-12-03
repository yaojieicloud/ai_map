# AddInDataWriterRegistrarRegisterT Method (CustomTypeIdentifier, LicensedFunction, SupportedFileExtension)

| AddInDataWriterRegistrarRegisterT Method (CustomTypeIdentifier, LicensedFunction, SupportedFileExtension) | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Registers a new data writer.Namespace:[Spotfire.Dxp.Application.Extension](N_Spotfire_Dxp_Application_Extension.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[AddInDataWriterRegistrar Class](T_Spotfire_Dxp_Application_Extension_AddIn_DataWriterRegistrar.md)Register Overload[Spotfire.Dxp.Application.Extension Namespace](N_Spotfire_Dxp_Application_Extension.md)