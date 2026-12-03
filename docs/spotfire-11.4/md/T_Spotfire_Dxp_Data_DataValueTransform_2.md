# DataValueTransformS, T Delegate

| DataValueTransformS, T Delegate | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Generic data value transform.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)