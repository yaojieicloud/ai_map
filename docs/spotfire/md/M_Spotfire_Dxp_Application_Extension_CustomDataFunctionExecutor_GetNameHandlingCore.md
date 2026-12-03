# CustomDataFunctionExecutorGetNameHandlingCore Method

| CustomDataFunctionExecutorGetNameHandlingCore Method | Spotfire 15.1 API Reference |
| --- | --- |

Note: This API is now obsolete.
Gets the settings that defines how name handling should be performed by the function executor.Namespace:[Spotfire.Dxp.Application.Extension](N_Spotfire_Dxp_Application_Extension.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
[ObsoleteAttribute("Column name escaping is deprecated.")] protected virtual DataFunctionNameHandling GetNameHandlingCore()
```

##### Return Value
Type:[DataFunctionNameHandling](T_Spotfire_Dxp_Data_DataFunctions_DataFunctionNameHandling.md)The name handling settings.
## Remarks

---
By default the setting is to escape non alpha numeric characters.
## Version Information

---

##### 
Supported in: 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1Obsolete (compiler warning) in 15.1Obsolete (compiler warning) in 15.0Obsolete (compiler warning) in 14.8Obsolete (compiler warning) in 14.7Obsolete (compiler warning) in 14.6Obsolete (compiler warning) in 14.5
## See Also

---

##### Reference
[CustomDataFunctionExecutor Class](T_Spotfire_Dxp_Application_Extension_CustomDataFunctionExecutor.md)[Spotfire.Dxp.Application.Extension Namespace](N_Spotfire_Dxp_Application_Extension.md)