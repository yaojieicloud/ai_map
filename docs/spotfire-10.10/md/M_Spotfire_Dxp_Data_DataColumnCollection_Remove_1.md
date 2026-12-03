# DataColumnCollectionRemove Method (IEnumerableDataColumn)

| DataColumnCollectionRemove Method (IEnumerableDataColumn) | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Remove columns from this collection.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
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
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[DataColumnCollection Class](T_Spotfire_Dxp_Data_DataColumnCollection.md)Remove Overload[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)