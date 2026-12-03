# AddInRegisterCalculations Method

| AddInRegisterCalculations Method | TIBCO Spotfire 10.10 API Reference |
| --- | --- |

Note: This API is now obsolete.
Override this method to extend the application with new calculations.

            For each new calculation, it is registered

            with the[AddInCalculationRegistrar](T_Spotfire_Dxp_Application_Extension_AddIn_CalculationRegistrar.md).Namespace:[Spotfire.Dxp.Application.Extension](N_Spotfire_Dxp_Application_Extension.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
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
Obsolete (compiler warning) in 10.10Obsolete (compiler warning) in 10.9Obsolete (compiler warning) in 10.8Obsolete (compiler warning) in 10.7Obsolete (compiler warning) in 10.6Obsolete (compiler warning) in 10.5Obsolete (compiler warning) in 10.4Obsolete (compiler warning) in 10.3Obsolete (compiler warning) in 10.2Obsolete (compiler warning) in 10.1Obsolete (compiler warning) in 10.0Obsolete (compiler warning) in 7.14Obsolete (compiler warning) in 7.13Obsolete (compiler warning) in 7.12Obsolete (compiler warning) in 7.11
## See Also

---

##### Reference
[AddIn Class](T_Spotfire_Dxp_Application_Extension_AddIn.md)[Spotfire.Dxp.Application.Extension Namespace](N_Spotfire_Dxp_Application_Extension.md)