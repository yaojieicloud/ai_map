# DataValueTransformS, T Delegate

| DataValueTransformS, T Delegate | Spotfire 15.1 API Reference |
| --- | --- |
Generic data value transform.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public delegate void DataValueTransform<S, T>( int count, int[] rowIndexes, S[] values, ref T[] transformedValues )
```

##### Parameters
countType:SystemInt32The number of values.rowIndexesType:SystemInt32The row indexes.valuesType:SThe input values.transformedValuesType:TThe output values.
##### Type Parameters
SThe input type.TThe output type.
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)