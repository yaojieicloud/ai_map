# CustomDataFunctionExecutorGetPromptRequestsCore Method

| CustomDataFunctionExecutorGetPromptRequestsCore Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Gets the prompt requests that can be constructed based on just the function definition

            metadata, without an actual function invocation.

            This is used during the data load phase, to be able to synchronously prompt for e.g.

            credentials before starting the asynchronous function execution.Namespace:[Spotfire.Dxp.Application.Extension](N_Spotfire_Dxp_Application_Extension.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[CustomDataFunctionExecutor Class](T_Spotfire_Dxp_Application_Extension_CustomDataFunctionExecutor.md)[Spotfire.Dxp.Application.Extension Namespace](N_Spotfire_Dxp_Application_Extension.md)