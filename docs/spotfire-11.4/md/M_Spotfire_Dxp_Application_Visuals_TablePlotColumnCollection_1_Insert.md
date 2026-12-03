# TablePlotColumnCollectionTInsert Method

| TablePlotColumnCollectionTInsert Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Creates a new[TablePlotColumn](T_Spotfire_Dxp_Application_Visuals_TablePlotColumn.md)fromcolumnNameand inserts it in the collection at the given index.Namespace:[Spotfire.Dxp.Application.Visuals](N_Spotfire_Dxp_Application_Visuals.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
public T Insert( int index, string columnName )
```

##### Parameters
indexType:SystemInt32The index in the collection where the column should be inserted.columnNameType:SystemStringThe name of the[DataColumn](T_Spotfire_Dxp_Data_DataColumn.md)in the datatable that this collection works on.
##### Return Value
Type:[T](T_Spotfire_Dxp_Application_Visuals_TablePlotColumnCollection_1.md)The newly created[TablePlotColumn](T_Spotfire_Dxp_Application_Visuals_TablePlotColumn.md)
## Exceptions

---

| Exception | Condition |
| --- | --- |
| ArgumentException | Ifindexis negative or larger than the number of columns in the collection. |
| ArgumentNullException | If thecolumnNameis null. |
| ArgumentException | If thecolumnNameis not a column in the datatable this collection works on. |

## Version Information

---

##### 
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[TablePlotColumnCollectionT Class](T_Spotfire_Dxp_Application_Visuals_TablePlotColumnCollection_1.md)[Spotfire.Dxp.Application.Visuals Namespace](N_Spotfire_Dxp_Application_Visuals.md)