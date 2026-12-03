# TableColumnCollectionAdd Method (VirtualColumn, TypeIdentifier)

| TableColumnCollectionAdd Method (VirtualColumn, TypeIdentifier) | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Adds a table plot column with a value

            renderer for the specified virtual column.Namespace:[Spotfire.Dxp.Application.Visuals](N_Spotfire_Dxp_Application_Visuals.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public void Add( VirtualColumn virtualColumn, TypeIdentifier rendererIdentifier )
```

##### Parameters
virtualColumnType:[Spotfire.Dxp.Data.VirtualColumnsVirtualColumn](T_Spotfire_Dxp_Data_VirtualColumns_VirtualColumn.md)The virtual column.rendererIdentifierType:[Spotfire.Dxp.Framework.DocumentModelTypeIdentifier](T_Spotfire_Dxp_Framework_DocumentModel_TypeIdentifier.md)The type identifier of the

            value renderer that the plot column should have.
## Exceptions

---

| Exception | Condition |
| --- | --- |
| ArgumentException | Thrown if a table plot column already exists for the virtual column. |
| ArgumentException | Thrown if therendererIdentifieris[VirtualValueRenderer](F_Spotfire_Dxp_Application_Visuals_ValueRenderers_ValueRendererTypeIdentifiers_VirtualValueRenderer.md). VirtualValueRenderer is not supported in the table plot, add a virtual column to the plot instead. |

## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[TableColumnCollection Class](T_Spotfire_Dxp_Application_Visuals_TableColumnCollection.md)Add Overload[Spotfire.Dxp.Application.Visuals Namespace](N_Spotfire_Dxp_Application_Visuals.md)