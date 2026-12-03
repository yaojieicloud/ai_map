# DocumentExport Method

| DocumentExport Method | Spotfire 15.1 API Reference |
| --- | --- |

Note: This API is now obsolete.
Exports the document to PDF using the settings and saves the result in the specified directory.Namespace:[Spotfire.Dxp.Application](N_Spotfire_Dxp_Application.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
[ObsoleteAttribute("Use Report.Export() to export a PDF from the analysis. Enumerate reports using the Document.GetReports() method.")] public void Export( PdfExportSettings settings, string fileName )
```

##### Parameters
settingsType:[Spotfire.Dxp.Application.ExportPdfExportSettings](T_Spotfire_Dxp_Application_Export_PdfExportSettings.md)The PDF export settings.fileNameType:SystemStringThe absolute path to the output file.
## Version Information

---

##### 
Obsolete (compiler warning) in 15.1Obsolete (compiler warning) in 15.0Obsolete (compiler warning) in 14.8Obsolete (compiler warning) in 14.7Obsolete (compiler warning) in 14.6Obsolete (compiler warning) in 14.5Obsolete (compiler warning) in 14.4Obsolete (compiler warning) in 14.3Obsolete (compiler warning) in 14.2Obsolete (compiler warning) in 14.1Obsolete (compiler warning) in 14.0Obsolete (compiler warning) in 12.5Obsolete (compiler warning) in 12.4Obsolete (compiler warning) in 12.3Obsolete (compiler warning) in 12.2Obsolete (compiler warning) in 12.1
## See Also

---

##### Reference
[Document Class](T_Spotfire_Dxp_Application_Document.md)[Spotfire.Dxp.Application Namespace](N_Spotfire_Dxp_Application.md)