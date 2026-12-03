# AddInRegisterProperties Method

| AddInRegisterProperties Method | Spotfire 15.1 API Reference |
| --- | --- |
Override this method to register custom properties with the application.

            Each property will be added to the[DataPropertyRegistry](T_Spotfire_Dxp_Data_DataPropertyRegistry.md).Namespace:[Spotfire.Dxp.Application.Extension](N_Spotfire_Dxp_Application_Extension.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
protected virtual void RegisterProperties( AddInPropertyRegistrar registrar )
```

##### Parameters
registrarType:[Spotfire.Dxp.Application.ExtensionAddInPropertyRegistrar](T_Spotfire_Dxp_Application_Extension_AddIn_PropertyRegistrar.md)Object responsible for registering new properties.
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[AddIn Class](T_Spotfire_Dxp_Application_Extension_AddIn.md)[Spotfire.Dxp.Application.Extension Namespace](N_Spotfire_Dxp_Application_Extension.md)