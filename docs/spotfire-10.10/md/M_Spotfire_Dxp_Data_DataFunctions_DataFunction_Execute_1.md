# DataFunctionExecute Method (DataFunctionCompletionCallback)

| DataFunctionExecute Method (DataFunctionCompletionCallback) | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Asynchronously executes the data function with a callback when the execution has been finished.

            There is no guarantee regarding timing when the function will be executed and when it has finished executing.Namespace:[Spotfire.Dxp.Data.DataFunctions](N_Spotfire_Dxp_Data_DataFunctions.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public void Execute( DataFunctionCompletionCallback completionCallback )
```

##### Parameters
completionCallbackType:[Spotfire.Dxp.Data.DataFunctionsDataFunctionCompletionCallback](T_Spotfire_Dxp_Data_DataFunctions_DataFunctionCompletionCallback.md)The callback that will be called when the function has finished executing.
## Remarks

---
Be careful when using the callback since it is easy to cause a deadlock if blocking

            on the result of the callback. The callback is not guaranteed to be executed on the application

            thread so invoke into the application thread if document modification is required.
There is no guarantee regarding timing when the function will be executed and when it has finished executing.

## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[DataFunction Class](T_Spotfire_Dxp_Data_DataFunctions_DataFunction.md)Execute Overload[Spotfire.Dxp.Data.DataFunctions Namespace](N_Spotfire_Dxp_Data_DataFunctions.md)