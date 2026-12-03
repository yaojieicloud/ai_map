# InsightImageType Enumeration

| InsightImageType Enumeration | Spotfire 15.1 API Reference |
| --- | --- |
Defines the types of images that can be shown for an insight.Namespace:[Spotfire.Dxp.Application.Insights](N_Spotfire_Dxp_Application_Insights.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public enum InsightImageType
```

## Members

---

|   | Member name | Value | Description |
| --- | --- | --- | --- |
|   | None | 0 | No image will be shown for this insight. |
|   | ActionIcon | 1 | Shows the icon of the action script or action mod executed by this insight. |
|   | InsightIcon | 2 | Shows the icon of the insight script or insight mod that generated this insight. |
|   | CustomIcon | 3 | Shows a custom icon. |
|   | LivePreview | 4 | Shows the actual resulting page or image from the action. Note that this is significantly more expensive to compute, as it requires executing the action script and rendering the resulting page or image, but can provide a more accurate preview of what the user can expect when executing the action. |
|   | Binary | 5 | Shows a binary preview image (e.g., PNG, JPEG) provided as raw byte data. This is useful for showing pre-rendered images from mod files without executing actions. |

## Version Information

---

##### 
Supported in: 15.1, 15.0
## See Also

---

##### Reference
[Spotfire.Dxp.Application.Insights Namespace](N_Spotfire_Dxp_Application_Insights.md)