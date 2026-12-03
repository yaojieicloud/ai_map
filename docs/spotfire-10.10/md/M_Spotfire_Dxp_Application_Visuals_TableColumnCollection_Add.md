# TableColumnCollectionAdd Method (DataColumn)

| TableColumnCollectionAdd Method (DataColumn) | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Adds a table plot column for the specified data column.Namespace:[Spotfire.Dxp.Application.Visuals](N_Spotfire_Dxp_Application_Visuals.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public void Add( DataColumn dataColumn )
```

##### Parameters
dataColumnType:[Spotfire.Dxp.DataDataColumn](T_Spotfire_Dxp_Data_DataColumn.md)The data column.
## Exceptions

---

| Exception | Condition |
| --- | --- |
| ArgumentException | Thrown if a table plot column already exists for the data column or the data column belongs to another data table than the one the plot is based on. |

## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[TableColumnCollection Class](T_Spotfire_Dxp_Application_Visuals_TableColumnCollection.md)Add Overload[Spotfire.Dxp.Application.Visuals Namespace](N_Spotfire_Dxp_Application_Visuals.md)