# TablePlotColumnCollectionTAdd Method

| TablePlotColumnCollectionTAdd Method | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Adds a[TablePlotColumn](T_Spotfire_Dxp_Application_Visuals_TablePlotColumn.md)representing the[DataColumn](T_Spotfire_Dxp_Data_DataColumn.md)namedcolumnNamein the[DataTable](T_Spotfire_Dxp_Data_DataTable.md)that this TablePlotColumnCollection works on.Namespace:[Spotfire.Dxp.Application.Visuals](N_Spotfire_Dxp_Application_Visuals.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public T Add( string columnName )
```

##### Parameters
columnNameType:SystemStringThe name of a[DataColumn](T_Spotfire_Dxp_Data_DataColumn.md)in the[DataTable](T_Spotfire_Dxp_Data_DataTable.md)that this TablePlotColumnCollection works on.
##### Return Value
Type:[T](T_Spotfire_Dxp_Application_Visuals_TablePlotColumnCollection_1.md)The newly created[TablePlotColumn](T_Spotfire_Dxp_Application_Visuals_TablePlotColumn.md)
## Exceptions

---

| Exception | Condition |
| --- | --- |
| ArgumentNullException | IfcolumnNameis null. |
| ArgumentException | IfcolumnNameis not a column in the datatable this collection works on. |

## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[TablePlotColumnCollectionT Class](T_Spotfire_Dxp_Application_Visuals_TablePlotColumnCollection_1.md)[Spotfire.Dxp.Application.Visuals Namespace](N_Spotfire_Dxp_Application_Visuals.md)