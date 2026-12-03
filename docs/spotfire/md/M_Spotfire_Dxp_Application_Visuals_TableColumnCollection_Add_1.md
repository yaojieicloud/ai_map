# TableColumnCollectionAdd Method (DataColumn, TypeIdentifier)

| TableColumnCollectionAdd Method (DataColumn, TypeIdentifier) | Spotfire 15.1 API Reference |
| --- | --- |
Adds a table plot column with a value renderer for the specified data

            column.Namespace:[Spotfire.Dxp.Application.Visuals](N_Spotfire_Dxp_Application_Visuals.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public void Add( DataColumn dataColumn, TypeIdentifier rendererIdentifier )
```

##### Parameters
dataColumnType:[Spotfire.Dxp.DataDataColumn](T_Spotfire_Dxp_Data_DataColumn.md)The data column.rendererIdentifierType:[Spotfire.Dxp.Framework.DocumentModelTypeIdentifier](T_Spotfire_Dxp_Framework_DocumentModel_TypeIdentifier.md)The type identifier of the value

            renderer that the plot column should have.
## Exceptions

---

| Exception | Condition |
| --- | --- |
| ArgumentException | Thrown if a table plot column already exists for the data column or the data column belongs to another data table than the one the plot is based on.<br>-or-<br>Thrown if therendererIdentifieris[VirtualValueRenderer](F_Spotfire_Dxp_Application_Visuals_ValueRenderers_ValueRendererTypeIdentifiers_VirtualValueRenderer.md). VirtualValueRenderer is not supported in the table plot, add a virtual column to the plot instead. |

## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[TableColumnCollection Class](T_Spotfire_Dxp_Application_Visuals_TableColumnCollection.md)Add Overload[Spotfire.Dxp.Application.Visuals Namespace](N_Spotfire_Dxp_Application_Visuals.md)