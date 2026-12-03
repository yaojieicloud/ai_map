# InsightImageLivePreview Method (InsightImage)

| InsightImageLivePreview Method (InsightImage) | Spotfire 15.1 API Reference |
| --- | --- |
Gets the setting to show a live preview of the insight result, with a fallback image that is shown when the

            live preview cannot be rendered, for instance when the rendering times out.Namespace:[Spotfire.Dxp.Application.Insights](N_Spotfire_Dxp_Application_Insights.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public static InsightImage LivePreview( InsightImage fallbackImage )
```

##### Parameters
fallbackImageType:[Spotfire.Dxp.Application.InsightsInsightImage](T_Spotfire_Dxp_Application_Insights_InsightImage.md)The image to show instead of the live preview. Any image except a live preview.
##### Return Value
Type:[InsightImage](T_Spotfire_Dxp_Application_Insights_InsightImage.md)The insight image.
## Version Information

---

##### 
Supported in: 15.1
## See Also

---

##### Reference
[InsightImage Class](T_Spotfire_Dxp_Application_Insights_InsightImage.md)LivePreview Overload[Spotfire.Dxp.Application.Insights Namespace](N_Spotfire_Dxp_Application_Insights.md)