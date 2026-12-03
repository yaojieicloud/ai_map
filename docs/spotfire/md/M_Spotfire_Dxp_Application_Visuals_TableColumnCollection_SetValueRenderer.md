# TableColumnCollectionSetValueRenderer Method (DataColumn, TypeIdentifier)

| TableColumnCollectionSetValueRenderer Method (DataColumn, TypeIdentifier) | Spotfire 15.1 API Reference |
| --- | --- |
Sets the value renderer for the plot column corresponding 

            to a given data column.Namespace:[Spotfire.Dxp.Application.Visuals](N_Spotfire_Dxp_Application_Visuals.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public ValueRendererSettings SetValueRenderer( DataColumn dataColumn, TypeIdentifier rendererIdentifier )
```

##### Parameters
dataColumnType:[Spotfire.Dxp.DataDataColumn](T_Spotfire_Dxp_Data_DataColumn.md)The data column to set the renderer for.rendererIdentifierType:[Spotfire.Dxp.Framework.DocumentModelTypeIdentifier](T_Spotfire_Dxp_Framework_DocumentModel_TypeIdentifier.md)The type identifier of the value renderer to set. 

            ValueRendererTypeIdentifiers.VirtualValueRenderer cannot be used, use[VirtualColumnProducers](P_Spotfire_Dxp_Application_Visuals_TablePlotBase_VirtualColumnProducers.md)to add virtual values to the table plot.
##### Return Value
Type:[ValueRendererSettings](T_Spotfire_Dxp_Application_Visuals_ValueRenderers_ValueRendererSettings.md)The newly created value renderer settings.
## Exceptions

---

| Exception | Condition |
| --- | --- |
| ArgumentException | Thrown if therendererIdentifieris[VirtualValueRenderer](F_Spotfire_Dxp_Application_Visuals_ValueRenderers_ValueRendererTypeIdentifiers_VirtualValueRenderer.md). VirtualValueRenderer is not supported in the table plot, add a virtual column to the plot instead. |

## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[TableColumnCollection Class](T_Spotfire_Dxp_Application_Visuals_TableColumnCollection.md)SetValueRenderer Overload[Spotfire.Dxp.Application.Visuals Namespace](N_Spotfire_Dxp_Application_Visuals.md)