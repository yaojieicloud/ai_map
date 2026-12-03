# ExportSettings Class

| ExportSettings Class | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Represents the base class for export settings.
## Inheritance Hierarchy

---
SystemObjectSpotfire.Dxp.Application.ExportExportSettings[Spotfire.Dxp.Application.ExportPdfExportSettings](T_Spotfire_Dxp_Application_Export_PdfExportSettings.md)Namespace:[Spotfire.Dxp.Application.Export](N_Spotfire_Dxp_Application_Export.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public abstract class ExportSettings
```

The ExportSettings type exposes the following members.

## Properties

---

|   | Name | Description |
| --- | --- | --- |
|   | [IncludeFilterSettings](P_Spotfire_Dxp_Application_Export_ExportSettings_IncludeFilterSettings.md) | Gets or sets a value indicating whether to include filter settings or not. Default value: True. |
|   | [IncludeNonVisibleContent](P_Spotfire_Dxp_Application_Export_ExportSettings_IncludeNonVisibleContent.md) | Gets or sets a value indicating whether to include non-visible content, e.g. trellis panels and complete tables. This is not applicable when exporting active page or all pages. Default value: False. |
|   | [IncludePageFooter](P_Spotfire_Dxp_Application_Export_ExportSettings_IncludePageFooter.md) | Gets or sets a value indicating whether to include page footers or not. Default value: False. |
|   | [IncludePageTitles](P_Spotfire_Dxp_Application_Export_ExportSettings_IncludePageTitles.md) | Gets or sets a value indicating whether to include page titles or not. Default value: True. |
|   | [IncludeVisualizationDescriptions](P_Spotfire_Dxp_Application_Export_ExportSettings_IncludeVisualizationDescriptions.md) | Gets or sets a value indicating whether to include visualization descriptions or not. Default value: False. |
|   | [IncludeVisualizationTitles](P_Spotfire_Dxp_Application_Export_ExportSettings_IncludeVisualizationTitles.md) | Gets or sets a value indicating whether to include visualization titles or not. Default value: True. |
|   | [PageFooter](P_Spotfire_Dxp_Application_Export_ExportSettings_PageFooter.md) | Gets or sets the text in the page footer. |
|   | [Scope](P_Spotfire_Dxp_Application_Export_ExportSettings_Scope.md) | Gets or sets the scope of the export. Default value: ActivePage. |
|   | [UseEntirePage](P_Spotfire_Dxp_Application_Export_ExportSettings_UseEntirePage.md) | Gets or sets a value indicating whether the entire page should be used. If True, the aspect ratio is not kept. Default value: False. |
Top
## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | Equals | Determines whether the specified Object is equal to the current Object.(Inherited fromObject.) |
|   | Finalize | Allows an object to try to free resources and perform other cleanup operations before it is reclaimed by garbage collection.(Inherited fromObject.) |
|   | GetHashCode | Serves as a hash function for a particular type.(Inherited fromObject.) |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | MemberwiseClone | Creates a shallow copy of the current Object.(Inherited fromObject.) |
|   | ToString | Returns a string that represents the current object.(Inherited fromObject.) |
Top
## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[Spotfire.Dxp.Application.Export Namespace](N_Spotfire_Dxp_Application_Export.md)