# IIterativeAccumulatorAccumulate Method

| IIterativeAccumulatorAccumulate Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Adds the next row, as an array of[DataValue](T_Spotfire_Dxp_Data_DataValue.md)s, to the accumulator.

            This method is called once for each row in the dataset.Namespace:[Spotfire.Dxp.Data.Computations](N_Spotfire_Dxp_Data_Computations.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[IIterativeAccumulator Interface](T_Spotfire_Dxp_Data_Computations_IIterativeAccumulator.md)[Spotfire.Dxp.Data.Computations Namespace](N_Spotfire_Dxp_Data_Computations.md)