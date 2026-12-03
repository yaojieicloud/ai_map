# DataValueCollectionFindNumericRange Method

| DataValueCollectionFindNumericRange Method | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Finds the minimum and maximum numeric values in a subset of the rows.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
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
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[DataValueCollection Class](T_Spotfire_Dxp_Data_DataValueCollection.md)[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)