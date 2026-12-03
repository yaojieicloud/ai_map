# DataFunctionCompletionCallback Delegate

| DataFunctionCompletionCallback Delegate | Spotfire 15.1 API Reference |
| --- | --- |
A delegate the is used to provide a callback for the execution of a[DataFunction](T_Spotfire_Dxp_Data_DataFunctions_DataFunction.md).Namespace:[Spotfire.Dxp.Data.DataFunctions](N_Spotfire_Dxp_Data_DataFunctions.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public delegate void DataFunctionCompletionCallback( bool completedSuccessfully )
```

##### Parameters
completedSuccessfullyType:SystemBooleanA value that is true if the execution completed successfully; false otherwise.
## Remarks

---
Be careful when using the callback since it is easy to cause a deadlock if blocking
            on the result of the callback. The callback is not guaranteed to be executed on the application
            thread so invoke into the application thread if document modification is required.
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[Spotfire.Dxp.Data.DataFunctions Namespace](N_Spotfire_Dxp_Data_DataFunctions.md)