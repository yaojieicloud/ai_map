# IIterativeAccumulatorAccumulate Method

| IIterativeAccumulatorAccumulate Method | Spotfire 15.1 API Reference |
| --- | --- |
Adds the next row, as an array of[DataValue](T_Spotfire_Dxp_Data_DataValue.md)s, to the accumulator.

            This method is called once for each row in the dataset.Namespace:[Spotfire.Dxp.Data.Computations](N_Spotfire_Dxp_Data_Computations.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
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
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[IIterativeAccumulator Interface](T_Spotfire_Dxp_Data_Computations_IIterativeAccumulator.md)[Spotfire.Dxp.Data.Computations Namespace](N_Spotfire_Dxp_Data_Computations.md)