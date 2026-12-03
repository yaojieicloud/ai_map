# TablePlotExportData Method

| TablePlotExportData Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Exports the visualization data.Namespace:[Spotfire.Dxp.Application.Visuals](N_Spotfire_Dxp_Application_Visuals.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
| NotSupportedException | If a DataWriter not is supported an Exception occures. |

## Examples

---

```csharp
using (Stream stream = new MemoryStream()) { tablePlot.ExportVisualizationData(DataWriterTypeIdentifiers.SpreadsheetDataWriter, stream); }
```

## Version Information

---

##### 
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[TablePlot Class](T_Spotfire_Dxp_Application_Visuals_TablePlot.md)[Spotfire.Dxp.Application.Visuals Namespace](N_Spotfire_Dxp_Application_Visuals.md)