# DataFunctionExecute Method (DataFunctionCompletionCallback)

| DataFunctionExecute Method (DataFunctionCompletionCallback) | Spotfire 15.1 API Reference |
| --- | --- |
Asynchronously executes the data function with a callback when the execution has been finished.

            There is no guarantee regarding timing when the function will be executed and when it has finished executing.Namespace:[Spotfire.Dxp.Data.DataFunctions](N_Spotfire_Dxp_Data_DataFunctions.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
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
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[DataFunction Class](T_Spotfire_Dxp_Data_DataFunctions_DataFunction.md)Execute Overload[Spotfire.Dxp.Data.DataFunctions Namespace](N_Spotfire_Dxp_Data_DataFunctions.md)