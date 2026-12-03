# AddInRegisterCalculations Method

| AddInRegisterCalculations Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |

Note: This API is now obsolete.
Override this method to extend the application with new calculations.

            For each new calculation, it is registered

            with the[AddInCalculationRegistrar](T_Spotfire_Dxp_Application_Extension_AddIn_CalculationRegistrar.md).Namespace:[Spotfire.Dxp.Application.Extension](N_Spotfire_Dxp_Application_Extension.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
[ObsoleteAttribute("Use datafunctions instead")] protected virtual void RegisterCalculations( AddInCalculationRegistrar registrar )
```

##### Parameters
registrarType:[Spotfire.Dxp.Application.ExtensionAddInCalculationRegistrar](T_Spotfire_Dxp_Application_Extension_AddIn_CalculationRegistrar.md)Object responsible for registering new calculation.
## Version Information

---

##### 
Obsolete (compiler warning) in 11.4Obsolete (compiler warning) in 11.3Obsolete (compiler warning) in 11.2Obsolete (compiler warning) in 11.1Obsolete (compiler warning) in 11.0Obsolete (compiler warning) in 10.10Obsolete (compiler warning) in 7.11
## See Also

---

##### Reference
[AddIn Class](T_Spotfire_Dxp_Application_Extension_AddIn.md)[Spotfire.Dxp.Application.Extension Namespace](N_Spotfire_Dxp_Application_Extension.md)