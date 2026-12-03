# AddInDataFunctionExecutorRegistrarRegister Method (TypeIdentifier, CustomDataFunctionExecutor, FunctionDefinitionModelFactory)

| AddInDataFunctionExecutorRegistrarRegister Method (TypeIdentifier, CustomDataFunctionExecutor, FunctionDefinitionModelFactory) | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Registers a new function executor.Namespace:[Spotfire.Dxp.Application.Extension](N_Spotfire_Dxp_Application_Extension.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
public void Register( TypeIdentifier type, CustomDataFunctionExecutor functionExecutor, FunctionDefinitionModelFactory factory )
```

##### Parameters
typeType:[Spotfire.Dxp.Framework.DocumentModelTypeIdentifier](T_Spotfire_Dxp_Framework_DocumentModel_TypeIdentifier.md)The type of the function executor.functionExecutorType:[Spotfire.Dxp.Application.ExtensionCustomDataFunctionExecutor](T_Spotfire_Dxp_Application_Extension_CustomDataFunctionExecutor.md)The function executor.factoryType:FunctionDefinitionModelFactoryThe function definition model factory.
## Version Information

---

##### 
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10
## See Also

---

##### Reference
[AddInDataFunctionExecutorRegistrar Class](T_Spotfire_Dxp_Application_Extension_AddIn_DataFunctionExecutorRegistrar.md)Register Overload[Spotfire.Dxp.Application.Extension Namespace](N_Spotfire_Dxp_Application_Extension.md)