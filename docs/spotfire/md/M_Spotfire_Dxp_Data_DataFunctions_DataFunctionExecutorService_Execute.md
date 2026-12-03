# DataFunctionExecutorServiceExecute Method

| DataFunctionExecutorServiceExecute Method | Spotfire 15.1 API Reference |
| --- | --- |
Execute a function using the inputs in the function invocation. When this function returns the outputs

            will be set in the invocation object.Namespace:[Spotfire.Dxp.Data.DataFunctions](N_Spotfire_Dxp_Data_DataFunctions.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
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
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[DataFunctionExecutorService Class](T_Spotfire_Dxp_Data_DataFunctions_DataFunctionExecutorService.md)[Spotfire.Dxp.Data.DataFunctions Namespace](N_Spotfire_Dxp_Data_DataFunctions.md)