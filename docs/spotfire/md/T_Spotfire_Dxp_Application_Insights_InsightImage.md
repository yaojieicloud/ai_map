# InsightImage Class

| InsightImage Class | Spotfire 15.1 API Reference |
| --- | --- |
Contains settings for the image or icon to show for an insight.
## Inheritance Hierarchy

---
SystemObjectSpotfire.Dxp.Application.InsightsInsightImageNamespace:[Spotfire.Dxp.Application.Insights](N_Spotfire_Dxp_Application_Insights.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public sealed class InsightImage
```

The InsightImage type exposes the following members.

## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | [ActionIcon](M_Spotfire_Dxp_Application_Insights_InsightImage_ActionIcon.md) | Gets the setting to show the icon of the action script or action mod executed by this insight. |
|   | [Binary(Byte)](M_Spotfire_Dxp_Application_Insights_InsightImage_Binary.md) | Gets the setting to show a binary preview image from raw byte data. |
|   | [Binary(String)](M_Spotfire_Dxp_Application_Insights_InsightImage_Binary_1.md) | Gets the setting to show a binary preview image loaded from a file path in an action mod. |
|   | [CustomIcon](M_Spotfire_Dxp_Application_Insights_InsightImage_CustomIcon.md) | Gets the setting to show a custom SVG icon. |
|   | Equals | Determines whether the specified object is equal to the current object.(Inherited fromObject.) |
|   | GetHashCode | Serves as the default hash function.(Inherited fromObject.) |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | [InsightIcon](M_Spotfire_Dxp_Application_Insights_InsightImage_InsightIcon.md) | Gets the setting to show the icon of the insight script or the current agent mod. |
|   | [LivePreview](M_Spotfire_Dxp_Application_Insights_InsightImage_LivePreview.md) | Gets the setting to show a live preview of the insight result. This will render the first new page or visual. Note that this may impact the overall performance and freeze the UI temporarily, depending on the complexity of the insight. |
|   | [LivePreview(InsightImage)](M_Spotfire_Dxp_Application_Insights_InsightImage_LivePreview_1.md) | Gets the setting to show a live preview of the insight result, with a fallback image that is shown when the live preview cannot be rendered, for instance when the rendering times out. |
|   | [LivePreview(Page)](M_Spotfire_Dxp_Application_Insights_InsightImage_LivePreview_2.md) | Gets the setting to show a live preview of a page as the insight result. Note that this may impact the overall performance and freeze the UI temporarily, depending on the complexity of the insight. |
|   | [LivePreview(Visual)](M_Spotfire_Dxp_Application_Insights_InsightImage_LivePreview_4.md) | Gets the setting to show a live preview of a visual as the insight result. Note that this may impact the overall performance and freeze the UI temporarily, depending on the complexity of the insight. |
|   | [LivePreview(Page, InsightImage)](M_Spotfire_Dxp_Application_Insights_InsightImage_LivePreview_3.md) | Gets the setting to show a live preview of a page as the insight result, with a fallback image that is shown when the live preview cannot be rendered, for instance when the rendering times out. |
|   | [LivePreview(Visual, InsightImage)](M_Spotfire_Dxp_Application_Insights_InsightImage_LivePreview_5.md) | Gets the setting to show a live preview of a visual as the insight result, with a fallback image that is shown when the live preview cannot be rendered, for instance when the rendering times out. |
|   | [None](M_Spotfire_Dxp_Application_Insights_InsightImage_None.md) | Gets the setting to show no icon. |
|   | ToString | Returns a string that represents the current object.(Inherited fromObject.) |
Top
## Version Information

---

##### 
Supported in: 15.1, 15.0
## See Also

---

##### Reference
[Spotfire.Dxp.Application.Insights Namespace](N_Spotfire_Dxp_Application_Insights.md)