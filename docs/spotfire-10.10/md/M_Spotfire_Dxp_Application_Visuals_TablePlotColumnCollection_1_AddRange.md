# TablePlotColumnCollectionTAddRange Method

| TablePlotColumnCollectionTAddRange Method | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Adds a[TablePlotColumn](T_Spotfire_Dxp_Application_Visuals_TablePlotColumn.md)for each column incolumnNames.Namespace:[Spotfire.Dxp.Application.Visuals](N_Spotfire_Dxp_Application_Visuals.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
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
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[TablePlotColumnCollectionT Class](T_Spotfire_Dxp_Application_Visuals_TablePlotColumnCollection_1.md)[Spotfire.Dxp.Application.Visuals Namespace](N_Spotfire_Dxp_Application_Visuals.md)