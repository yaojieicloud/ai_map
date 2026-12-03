# TablePlotExportData Method

| TablePlotExportData Method | Spotfire 15.1 API Reference |
| --- | --- |
Exports the visualization data.Namespace:[Spotfire.Dxp.Application.Visuals](N_Spotfire_Dxp_Application_Visuals.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public void ExportData( TypeIdentifier typeIdentifier, Stream stream )
```

##### Parameters
typeIdentifierType:[Spotfire.Dxp.Framework.DocumentModelTypeIdentifier](T_Spotfire_Dxp_Framework_DocumentModel_TypeIdentifier.md)The type identifier.streamType:System.IOStreamThe stream.
## Exceptions

---

| Exception | Condition |
| --- | --- |
| NotSupportedException | If a DataWriter not is supported an Exception occurs. |

## Examples

---

```csharp
using (Stream stream = new MemoryStream()) { tablePlot.ExportVisualizationData(DataWriterTypeIdentifiers.SpreadsheetDataWriter, stream); }
```

## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[TablePlot Class](T_Spotfire_Dxp_Application_Visuals_TablePlot.md)[Spotfire.Dxp.Application.Visuals Namespace](N_Spotfire_Dxp_Application_Visuals.md)