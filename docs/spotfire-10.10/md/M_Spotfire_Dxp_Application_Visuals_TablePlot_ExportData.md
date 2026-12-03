# TablePlotExportData Method

| TablePlotExportData Method | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Exports the visualization data.Namespace:[Spotfire.Dxp.Application.Visuals](N_Spotfire_Dxp_Application_Visuals.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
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
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[TablePlot Class](T_Spotfire_Dxp_Application_Visuals_TablePlot.md)[Spotfire.Dxp.Application.Visuals Namespace](N_Spotfire_Dxp_Application_Visuals.md)