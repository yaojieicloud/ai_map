# DataValueCollectionGetMinValue Method (IEnumerableInt32)

| DataValueCollectionGetMinValue Method (IEnumerableInt32) | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Gets the minimum value in a subset of the rows.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
public abstract DataValue GetMinValue( IEnumerable<int> rowIndexes )
```

##### Parameters
rowIndexesType:System.Collections.GenericIEnumerableInt32The subset of the rows.
##### Return Value
Type:[DataValue](T_Spotfire_Dxp_Data_DataValue.md)The minimum value.
## Exceptions

---

| Exception | Condition |
| --- | --- |
| ArgumentNullException | Thrown if rowIndexes is null. |

## Version Information

---

##### 
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[DataValueCollection Class](T_Spotfire_Dxp_Data_DataValueCollection.md)GetMinValue Overload[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)