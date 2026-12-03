# DataFunctionOperationOutputParameter Property

| DataFunctionOperationOutputParameter Property | Spotfire 15.1 API Reference |
| --- | --- |
Gets the[OutputParameter](T_Spotfire_Dxp_Data_DataFunctions_OutputParameter.md)for the[DataFunction](P_Spotfire_Dxp_Data_DataOperations_DataFunctionOperation_DataFunction.md).Namespace:[Spotfire.Dxp.Data.DataOperations](N_Spotfire_Dxp_Data_DataOperations.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public OutputParameter OutputParameter { get; }
```

##### Property Value
Type:[OutputParameter](T_Spotfire_Dxp_Data_DataFunctions_OutputParameter.md)
## Remarks

---
A[DataFunction](T_Spotfire_Dxp_Data_DataFunctions_DataFunction.md)can have several outputs.

            The returned value may benull, indicating that the output parameter has been removed or replaced.
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[DataFunctionOperation Class](T_Spotfire_Dxp_Data_DataOperations_DataFunctionOperation.md)[Spotfire.Dxp.Data.DataOperations Namespace](N_Spotfire_Dxp_Data_DataOperations.md)