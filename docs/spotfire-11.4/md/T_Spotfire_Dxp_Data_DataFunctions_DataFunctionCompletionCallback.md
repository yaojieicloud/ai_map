# DataFunctionCompletionCallback Delegate

| DataFunctionCompletionCallback Delegate | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
A delegate the is used to provide a callback for the execution of a[DataFunction](T_Spotfire_Dxp_Data_DataFunctions_DataFunction.md).Namespace:[Spotfire.Dxp.Data.DataFunctions](N_Spotfire_Dxp_Data_DataFunctions.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[Spotfire.Dxp.Data.DataFunctions Namespace](N_Spotfire_Dxp_Data_DataFunctions.md)