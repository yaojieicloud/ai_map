# CustomDataFunctionExecutorExecuteFunctionCore Method

| CustomDataFunctionExecutorExecuteFunctionCore Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Execute a function invocation. The executor is expected to add the output results to the invocation

            object.Namespace:[Spotfire.Dxp.Application.Extension](N_Spotfire_Dxp_Application_Extension.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
protected abstract IEnumerable<Object> ExecuteFunctionCore( DataFunctionInvocation invocation )
```

##### Parameters
invocationType:[Spotfire.Dxp.Data.DataFunctionsDataFunctionInvocation](T_Spotfire_Dxp_Data_DataFunctions_DataFunctionInvocation.md)The function invocation.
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