# TableColumnCollectionAdd Method (DataColumn)

| TableColumnCollectionAdd Method (DataColumn) | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Adds a table plot column for the specified data column.Namespace:[Spotfire.Dxp.Application.Visuals](N_Spotfire_Dxp_Application_Visuals.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[TableColumnCollection Class](T_Spotfire_Dxp_Application_Visuals_TableColumnCollection.md)Add Overload[Spotfire.Dxp.Application.Visuals Namespace](N_Spotfire_Dxp_Application_Visuals.md)