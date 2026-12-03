# DataValueTransformS, T Delegate

| DataValueTransformS, T Delegate | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Generic data value transform.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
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
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)