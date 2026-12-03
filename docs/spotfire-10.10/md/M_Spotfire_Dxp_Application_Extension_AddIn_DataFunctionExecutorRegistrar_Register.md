# AddInDataFunctionExecutorRegistrarRegister Method (TypeIdentifier, CustomDataFunctionExecutor)

| AddInDataFunctionExecutorRegistrarRegister Method (TypeIdentifier, CustomDataFunctionExecutor) | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Registers a new function executor which will not show up in the manage functions dialog.Namespace:[Spotfire.Dxp.Application.Extension](N_Spotfire_Dxp_Application_Extension.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public void Register( TypeIdentifier type, CustomDataFunctionExecutor functionExecutor )
```

##### Parameters
typeType:[Spotfire.Dxp.Framework.DocumentModelTypeIdentifier](T_Spotfire_Dxp_Framework_DocumentModel_TypeIdentifier.md)The type of the function executor.functionExecutorType:[Spotfire.Dxp.Application.ExtensionCustomDataFunctionExecutor](T_Spotfire_Dxp_Application_Extension_CustomDataFunctionExecutor.md)The function executor.
## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[AddInDataFunctionExecutorRegistrar Class](T_Spotfire_Dxp_Application_Extension_AddIn_DataFunctionExecutorRegistrar.md)Register Overload[Spotfire.Dxp.Application.Extension Namespace](N_Spotfire_Dxp_Application_Extension.md)