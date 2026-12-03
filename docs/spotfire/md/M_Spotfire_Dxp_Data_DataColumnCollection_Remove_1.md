# DataColumnCollectionRemove Method (IEnumerableDataColumn)

| DataColumnCollectionRemove Method (IEnumerableDataColumn) | Spotfire 15.1 API Reference |
| --- | --- |
Remove columns from this collection.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public void Remove( IEnumerable<DataColumn> dataColumns )
```

##### Parameters
dataColumnsType:System.Collections.GenericIEnumerable[DataColumn](T_Spotfire_Dxp_Data_DataColumn.md)The columns to remove.
## Exceptions

---

| Exception | Condition |
| --- | --- |
| ArgumentException | Thrown if one the columns is not part of this collection. |

## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[DataColumnCollection Class](T_Spotfire_Dxp_Data_DataColumnCollection.md)Remove Overload[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)