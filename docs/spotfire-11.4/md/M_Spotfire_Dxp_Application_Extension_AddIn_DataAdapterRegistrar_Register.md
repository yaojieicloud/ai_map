# AddInDataAdapterRegistrarRegister Method

| AddInDataAdapterRegistrarRegister Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Registers a new data adapter factory.Namespace:[Spotfire.Dxp.Application.Extension](N_Spotfire_Dxp_Application_Extension.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
public void Register( DataAdapterFactory factory, params LicensedFunction[] requiredLicenses )
```

##### Parameters
factoryType:DataAdapterFactoryA data adapter factory.requiredLicensesType:[Spotfire.Dxp.Framework.LicenseLicensedFunction](T_Spotfire_Dxp_Framework_License_LicensedFunction.md)The required licenses.
## Version Information

---

##### 
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[AddInDataAdapterRegistrar Class](T_Spotfire_Dxp_Application_Extension_AddIn_DataAdapterRegistrar.md)[Spotfire.Dxp.Application.Extension Namespace](N_Spotfire_Dxp_Application_Extension.md)