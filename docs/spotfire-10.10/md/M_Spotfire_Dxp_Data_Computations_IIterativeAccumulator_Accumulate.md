# IIterativeAccumulatorAccumulate Method

| IIterativeAccumulatorAccumulate Method | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Adds the next row, as an array of[DataValue](T_Spotfire_Dxp_Data_DataValue.md)s, to the accumulator.

            This method is called once for each row in the dataset.Namespace:[Spotfire.Dxp.Data.Computations](N_Spotfire_Dxp_Data_Computations.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
void Accumulate( DataValue[] values )
```

##### Parameters
valuesType:[Spotfire.Dxp.DataDataValue](T_Spotfire_Dxp_Data_DataValue.md)The data values for the current row..
## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[IIterativeAccumulator Interface](T_Spotfire_Dxp_Data_Computations_IIterativeAccumulator.md)[Spotfire.Dxp.Data.Computations Namespace](N_Spotfire_Dxp_Data_Computations.md)