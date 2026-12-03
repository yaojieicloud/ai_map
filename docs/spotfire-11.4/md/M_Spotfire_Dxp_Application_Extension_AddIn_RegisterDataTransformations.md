# AddInRegisterDataTransformations Method

| AddInRegisterDataTransformations Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Override this method to extend the application with new data transformations.

            For each new type of data transformation, aDataTransformationFactoryis registered

            with the[AddInDataTransformationRegistrar](T_Spotfire_Dxp_Application_Extension_AddIn_DataTransformationRegistrar.md).Namespace:[Spotfire.Dxp.Application.Extension](N_Spotfire_Dxp_Application_Extension.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
protected virtual void RegisterDataTransformations( AddInDataTransformationRegistrar registrar )
```

##### Parameters
registrarType:[Spotfire.Dxp.Application.ExtensionAddInDataTransformationRegistrar](T_Spotfire_Dxp_Application_Extension_AddIn_DataTransformationRegistrar.md)Object responsible for registering new data transformations.
## Version Information

---

##### 
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[AddIn Class](T_Spotfire_Dxp_Application_Extension_AddIn.md)[Spotfire.Dxp.Application.Extension Namespace](N_Spotfire_Dxp_Application_Extension.md)