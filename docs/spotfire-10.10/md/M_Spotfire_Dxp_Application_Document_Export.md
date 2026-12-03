# DocumentExport Method

| DocumentExport Method | TIBCO Spotfire 10.10 API Reference |
| --- | --- |

Note: This API is now obsolete.
Exports the document to PDF using the settings and saves the result in the specified directory.Namespace:[Spotfire.Dxp.Application](N_Spotfire_Dxp_Application.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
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
Supported in: 7.11Obsolete (compiler warning) in 10.10Obsolete (compiler warning) in 10.9Obsolete (compiler warning) in 10.8Obsolete (compiler warning) in 10.7Obsolete (compiler warning) in 10.6Obsolete (compiler warning) in 10.5Obsolete (compiler warning) in 10.4Obsolete (compiler warning) in 10.3Obsolete (compiler warning) in 10.2Obsolete (compiler warning) in 10.1Obsolete (compiler warning) in 10.0Obsolete (compiler warning) in 7.14Obsolete (compiler warning) in 7.13Obsolete (compiler warning) in 7.12
## See Also

---

##### Reference
[Document Class](T_Spotfire_Dxp_Application_Document.md)[Spotfire.Dxp.Application Namespace](N_Spotfire_Dxp_Application.md)