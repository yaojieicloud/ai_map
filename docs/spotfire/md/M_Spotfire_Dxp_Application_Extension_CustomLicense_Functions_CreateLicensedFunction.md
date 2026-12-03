# CustomLicenseFunctionsCreateLicensedFunction Method

| CustomLicenseFunctionsCreateLicensedFunction Method | Spotfire 15.1 API Reference |
| --- | --- |
Creates a licensed function given the id, name, and the description.Namespace:[Spotfire.Dxp.Application.Extension](N_Spotfire_Dxp_Application_Extension.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
protected static LicensedFunction CreateLicensedFunction( string id, string name, string description )
```

##### Parameters
idType:SystemStringThe identifier of the license.nameType:SystemStringThe name of the license.descriptionType:SystemStringThe license description.
##### Return Value
Type:[LicensedFunction](T_Spotfire_Dxp_Framework_License_LicensedFunction.md)The created licensed function.
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[CustomLicenseFunctions Class](T_Spotfire_Dxp_Application_Extension_CustomLicense_Functions.md)[Spotfire.Dxp.Application.Extension Namespace](N_Spotfire_Dxp_Application_Extension.md)