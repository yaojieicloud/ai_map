# DataValueCollectionFindNumericRange Method

| DataValueCollectionFindNumericRange Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Finds the minimum and maximum numeric values in a subset of the rows.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
public abstract Range FindNumericRange( IndexSet rowIndexes )
```

##### Parameters
rowIndexesType:[Spotfire.Dxp.DataIndexSet](T_Spotfire_Dxp_Data_IndexSet.md)The row indexes.
##### Return Value
Type:[Range](T_Spotfire_Dxp_Data_Range.md)The minimum and maximum as a[Range](T_Spotfire_Dxp_Data_Range.md).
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
[DataValueCollection Class](T_Spotfire_Dxp_Data_DataValueCollection.md)[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)