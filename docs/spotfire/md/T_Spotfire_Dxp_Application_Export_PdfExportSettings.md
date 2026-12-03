# PdfExportSettings Class

| PdfExportSettings Class | Spotfire 15.1 API Reference |
| --- | --- |

Note: This API is now obsolete.
Settings used when exporting to PDF.
## Inheritance Hierarchy

---
SystemObject[Spotfire.Dxp.Application.ExportExportSettings](T_Spotfire_Dxp_Application_Export_ExportSettings.md)Spotfire.Dxp.Application.ExportPdfExportSettingsNamespace:[Spotfire.Dxp.Application.Export](N_Spotfire_Dxp_Application_Export.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
[ObsoleteAttribute("Use Report.Export() to export a PDF from the analysis. Enumerate reports using the Document.GetReports() method.")] public sealed class PdfExportSettings : ExportSettings
```

The PdfExportSettings type exposes the following members.

## Constructors

---

|   | Name | Description |
| --- | --- | --- |
|   | [PdfExportSettings](M_Spotfire_Dxp_Application_Export_PdfExportSettings__ctor.md) | Initializes a new instance of the PdfExportSettings class. |
Top
## Properties

---

|   | Name | Description |
| --- | --- | --- |
|   | [IncludeFilterSettings](P_Spotfire_Dxp_Application_Export_ExportSettings_IncludeFilterSettings.md) | Gets or sets a value indicating whether to include filter settings or not. Default value: True.(Inherited from[ExportSettings](T_Spotfire_Dxp_Application_Export_ExportSettings.md).) |
|   | [IncludeNonVisibleContent](P_Spotfire_Dxp_Application_Export_ExportSettings_IncludeNonVisibleContent.md) | Gets or sets a value indicating whether to include non-visible content, e.g. trellis panels and complete tables. This is not applicable when exporting active page or all pages. Default value: False.(Inherited from[ExportSettings](T_Spotfire_Dxp_Application_Export_ExportSettings.md).) |
|   | [IncludePageFooter](P_Spotfire_Dxp_Application_Export_ExportSettings_IncludePageFooter.md) | Gets or sets a value indicating whether to include page footers or not. Default value: False.(Inherited from[ExportSettings](T_Spotfire_Dxp_Application_Export_ExportSettings.md).) |
|   | [IncludePageTitles](P_Spotfire_Dxp_Application_Export_ExportSettings_IncludePageTitles.md) | Gets or sets a value indicating whether to include page titles or not. Default value: True.(Inherited from[ExportSettings](T_Spotfire_Dxp_Application_Export_ExportSettings.md).) |
|   | [IncludeVisualizationDescriptions](P_Spotfire_Dxp_Application_Export_ExportSettings_IncludeVisualizationDescriptions.md) | Gets or sets a value indicating whether to include visualization descriptions or not. Default value: False.(Inherited from[ExportSettings](T_Spotfire_Dxp_Application_Export_ExportSettings.md).) |
|   | [IncludeVisualizationTitles](P_Spotfire_Dxp_Application_Export_ExportSettings_IncludeVisualizationTitles.md) | Gets or sets a value indicating whether to include visualization titles or not. Default value: True.(Inherited from[ExportSettings](T_Spotfire_Dxp_Application_Export_ExportSettings.md).) |
|   | [PageFooter](P_Spotfire_Dxp_Application_Export_ExportSettings_PageFooter.md) | Gets or sets the text in the page footer.(Inherited from[ExportSettings](T_Spotfire_Dxp_Application_Export_ExportSettings.md).) |
|   | [PageOrientation](P_Spotfire_Dxp_Application_Export_PdfExportSettings_PageOrientation.md) | Gets or sets the page orientation. Default value: Landscape. |
|   | [PaperSize](P_Spotfire_Dxp_Application_Export_PdfExportSettings_PaperSize.md) | Gets or sets the paper size. Default value: Letter. |
|   | [Scope](P_Spotfire_Dxp_Application_Export_ExportSettings_Scope.md) | Gets or sets the scope of the export. Default value: ActivePage.(Inherited from[ExportSettings](T_Spotfire_Dxp_Application_Export_ExportSettings.md).) |
|   | [UseEntirePage](P_Spotfire_Dxp_Application_Export_ExportSettings_UseEntirePage.md) | Gets or sets a value indicating whether the entire page should be used. If True, the aspect ratio is not kept. Default value: False.(Inherited from[ExportSettings](T_Spotfire_Dxp_Application_Export_ExportSettings.md).) |
Top
## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | Equals | Determines whether the specified object is equal to the current object.(Inherited fromObject.) |
|   | GetHashCode | Serves as the default hash function.(Inherited fromObject.) |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | ToString | Returns a string that represents the current object.(Inherited fromObject.) |
Top
## Version Information

---

##### 
Obsolete (compiler warning) in 15.1Obsolete (compiler warning) in 15.0Obsolete (compiler warning) in 14.8Obsolete (compiler warning) in 14.7Obsolete (compiler warning) in 14.6Obsolete (compiler warning) in 14.5Obsolete (compiler warning) in 14.4Obsolete (compiler warning) in 14.3Obsolete (compiler warning) in 14.2Obsolete (compiler warning) in 14.1Obsolete (compiler warning) in 14.0Obsolete (compiler warning) in 12.5Obsolete (compiler warning) in 12.4Obsolete (compiler warning) in 12.3Obsolete (compiler warning) in 12.2Obsolete (compiler warning) in 12.1
## See Also

---

##### Reference
[Spotfire.Dxp.Application.Export Namespace](N_Spotfire_Dxp_Application_Export.md)