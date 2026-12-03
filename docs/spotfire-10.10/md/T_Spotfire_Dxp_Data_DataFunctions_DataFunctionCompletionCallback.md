# DataFunctionCompletionCallback Delegate

| DataFunctionCompletionCallback Delegate | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
A delegate the is used to provide a callback for the execution of a[DataFunction](T_Spotfire_Dxp_Data_DataFunctions_DataFunction.md).Namespace:[Spotfire.Dxp.Data.DataFunctions](N_Spotfire_Dxp_Data_DataFunctions.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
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
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[Spotfire.Dxp.Data.DataFunctions Namespace](N_Spotfire_Dxp_Data_DataFunctions.md)