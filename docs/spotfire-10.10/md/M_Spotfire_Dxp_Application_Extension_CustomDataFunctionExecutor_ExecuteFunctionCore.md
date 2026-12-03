# CustomDataFunctionExecutorExecuteFunctionCore Method

| CustomDataFunctionExecutorExecuteFunctionCore Method | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Execute a function invocation. The executor is expected to add the output results to the invocation

            object.Namespace:[Spotfire.Dxp.Application.Extension](N_Spotfire_Dxp_Application_Extension.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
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
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[CustomDataFunctionExecutor Class](T_Spotfire_Dxp_Application_Extension_CustomDataFunctionExecutor.md)[Spotfire.Dxp.Application.Extension Namespace](N_Spotfire_Dxp_Application_Extension.md)