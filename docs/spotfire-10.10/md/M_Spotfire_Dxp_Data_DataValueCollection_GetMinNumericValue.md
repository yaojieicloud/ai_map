# DataValueCollectionGetMinNumericValue Method

| DataValueCollectionGetMinNumericValue Method | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Gets the minimum numeric value within in a subset of the rows.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public abstract DataValue<double> GetMinNumericValue( IEnumerable<int> rowIndexes )
```

##### Parameters
rowIndexesType:System.Collections.GenericIEnumerableInt32The subset of the rows.
##### Return Value
Type:[DataValue](T_Spotfire_Dxp_Data_DataValue_1.md)DoubleThe minimum numeric value.
## Exceptions

---

| Exception | Condition |
| --- | --- |
| ArgumentNullException | Thrown if rowIndexes is null. |

## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[DataValueCollection Class](T_Spotfire_Dxp_Data_DataValueCollection.md)[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)