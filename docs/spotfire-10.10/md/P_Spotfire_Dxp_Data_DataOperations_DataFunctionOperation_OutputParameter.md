# DataFunctionOperationOutputParameter Property

| DataFunctionOperationOutputParameter Property | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Gets the[OutputParameter](T_Spotfire_Dxp_Data_DataFunctions_OutputParameter.md)for the[DataFunction](P_Spotfire_Dxp_Data_DataOperations_DataFunctionOperation_DataFunction.md).Namespace:[Spotfire.Dxp.Data.DataOperations](N_Spotfire_Dxp_Data_DataOperations.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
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
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[DataFunctionOperation Class](T_Spotfire_Dxp_Data_DataOperations_DataFunctionOperation.md)[Spotfire.Dxp.Data.DataOperations Namespace](N_Spotfire_Dxp_Data_DataOperations.md)