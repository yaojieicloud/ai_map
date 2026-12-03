# TableColumnCollectionAdd Method (VirtualColumn)

| TableColumnCollectionAdd Method (VirtualColumn) | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Adds a table plot column for the specified virtual column.Namespace:[Spotfire.Dxp.Application.Visuals](N_Spotfire_Dxp_Application_Visuals.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
public void Add( VirtualColumn virtualColumn )
```

##### Parameters
virtualColumnType:[Spotfire.Dxp.Data.VirtualColumnsVirtualColumn](T_Spotfire_Dxp_Data_VirtualColumns_VirtualColumn.md)The virtual column.
## Exceptions

---

| Exception | Condition |
| --- | --- |
| ArgumentException | Thrown if a table plot column already exists for the virtual column. |

## Version Information

---

##### 
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[TableColumnCollection Class](T_Spotfire_Dxp_Application_Visuals_TableColumnCollection.md)Add Overload[Spotfire.Dxp.Application.Visuals Namespace](N_Spotfire_Dxp_Application_Visuals.md)