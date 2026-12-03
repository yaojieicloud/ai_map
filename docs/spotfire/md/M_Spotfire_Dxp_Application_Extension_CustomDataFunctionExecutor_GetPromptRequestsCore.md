# CustomDataFunctionExecutorGetPromptRequestsCore Method

| CustomDataFunctionExecutorGetPromptRequestsCore Method | Spotfire 15.1 API Reference |
| --- | --- |
Gets the prompt requests that can be constructed based on just the function definition

            metadata, without an actual function invocation.

            This is used during the data load phase, to be able to synchronously prompt for e.g.

            credentials before starting the asynchronous function execution.Namespace:[Spotfire.Dxp.Application.Extension](N_Spotfire_Dxp_Application_Extension.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
protected virtual IEnumerable<Object> GetPromptRequestsCore( ImportContext importContext, DataFunctionDefinition functionDefinition )
```

##### Parameters
importContextType:[Spotfire.Dxp.Data.ImportImportContext](T_Spotfire_Dxp_Data_Import_ImportContext.md)An import context.functionDefinitionType:[Spotfire.Dxp.Data.DataFunctionsDataFunctionDefinition](T_Spotfire_Dxp_Data_DataFunctions_DataFunctionDefinition.md)The function definition.
##### Return Value
Type:IEnumerableObjectThe prompt models to return, the implementor is expected to use the yield return pattern.
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[CustomDataFunctionExecutor Class](T_Spotfire_Dxp_Application_Extension_CustomDataFunctionExecutor.md)[Spotfire.Dxp.Application.Extension Namespace](N_Spotfire_Dxp_Application_Extension.md)