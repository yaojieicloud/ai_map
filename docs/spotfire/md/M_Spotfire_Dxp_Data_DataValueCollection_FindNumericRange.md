# DataValueCollectionFindNumericRange Method

| DataValueCollectionFindNumericRange Method | Spotfire 15.1 API Reference |
| --- | --- |
Finds the minimum and maximum numeric values in a subset of the rows.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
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
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[DataValueCollection Class](T_Spotfire_Dxp_Data_DataValueCollection.md)[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)