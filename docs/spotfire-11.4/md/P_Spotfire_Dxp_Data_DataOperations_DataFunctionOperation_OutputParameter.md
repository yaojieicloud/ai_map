# DataFunctionOperationOutputParameter Property

| DataFunctionOperationOutputParameter Property | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Gets the[OutputParameter](T_Spotfire_Dxp_Data_DataFunctions_OutputParameter.md)for the[DataFunction](P_Spotfire_Dxp_Data_DataOperations_DataFunctionOperation_DataFunction.md).Namespace:[Spotfire.Dxp.Data.DataOperations](N_Spotfire_Dxp_Data_DataOperations.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[DataFunctionOperation Class](T_Spotfire_Dxp_Data_DataOperations_DataFunctionOperation.md)[Spotfire.Dxp.Data.DataOperations Namespace](N_Spotfire_Dxp_Data_DataOperations.md)