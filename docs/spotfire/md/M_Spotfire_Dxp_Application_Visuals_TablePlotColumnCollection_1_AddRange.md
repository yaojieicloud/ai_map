# TablePlotColumnCollectionTAddRange Method

| TablePlotColumnCollectionTAddRange Method | Spotfire 15.1 API Reference |
| --- | --- |
Adds a[TablePlotColumn](T_Spotfire_Dxp_Application_Visuals_TablePlotColumn.md)for each column incolumnNames.Namespace:[Spotfire.Dxp.Application.Visuals](N_Spotfire_Dxp_Application_Visuals.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public void AddRange( IEnumerable<string> columnNames )
```

##### Parameters
columnNamesType:System.Collections.GenericIEnumerableStringThe names of[DataColumn](T_Spotfire_Dxp_Data_DataColumn.md)s in the[DataTable](T_Spotfire_Dxp_Data_DataTable.md)that this TablePlotColumnCollection works on.
## Exceptions

---

| Exception | Condition |
| --- | --- |
| ArgumentNullException | If any columnName incolumnNamesorcolumnNamesitself is null. |
| ArgumentException | If any columnName incolumnNamesis not a column in the datatable this collection works on. |

## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[TablePlotColumnCollectionT Class](T_Spotfire_Dxp_Application_Visuals_TablePlotColumnCollection_1.md)[Spotfire.Dxp.Application.Visuals Namespace](N_Spotfire_Dxp_Application_Visuals.md)