# DataFunctionExecutorServiceExecute Method

| DataFunctionExecutorServiceExecute Method | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Execute a function using the inputs in the function invocation. When this function returns the outputs

            will be set in the invocation object.Namespace:[Spotfire.Dxp.Data.DataFunctions](N_Spotfire_Dxp_Data_DataFunctions.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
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
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[DataFunctionExecutorService Class](T_Spotfire_Dxp_Data_DataFunctions_DataFunctionExecutorService.md)[Spotfire.Dxp.Data.DataFunctions Namespace](N_Spotfire_Dxp_Data_DataFunctions.md)