# DataFunctionExecutorServiceExecute Method

| DataFunctionExecutorServiceExecute Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Execute a function using the inputs in the function invocation. When this function returns the outputs

            will be set in the invocation object.Namespace:[Spotfire.Dxp.Data.DataFunctions](N_Spotfire_Dxp_Data_DataFunctions.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
public void Execute( DataFunctionInvocation invocation )
```

##### Parameters
invocationType:[Spotfire.Dxp.Data.DataFunctionsDataFunctionInvocation](T_Spotfire_Dxp_Data_DataFunctions_DataFunctionInvocation.md)The function invocation.
## Exceptions

---

| Exception | Condition |
| --- | --- |
| [DataFunctionExecutorException](T_Spotfire_Dxp_Data_Exceptions_DataFunctionExecutorException.md) | Thrown if an error occured in the executor. |

## Version Information

---

##### 
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[DataFunctionExecutorService Class](T_Spotfire_Dxp_Data_DataFunctions_DataFunctionExecutorService.md)[Spotfire.Dxp.Data.DataFunctions Namespace](N_Spotfire_Dxp_Data_DataFunctions.md)