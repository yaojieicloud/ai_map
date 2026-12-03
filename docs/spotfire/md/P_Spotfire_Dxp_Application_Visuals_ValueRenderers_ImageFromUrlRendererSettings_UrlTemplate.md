# ImageFromUrlRendererSettingsUrlTemplate Property

| ImageFromUrlRendererSettingsUrlTemplate Property | Spotfire 15.1 API Reference |
| --- | --- |
Gets or sets the Url template.Namespace:[Spotfire.Dxp.Application.Visuals.ValueRenderers](N_Spotfire_Dxp_Application_Visuals_ValueRenderers.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public string UrlTemplate { get; set; }
```

##### Property Value
Type:StringThe Url template.
## Remarks

---
The Url template is a string, where "{$}" (without quotes)

            will be replaced by a data value, "{$width}" and "{$height}" will be replaced by the width and height of the requested image.
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[ImageFromUrlRendererSettings Class](T_Spotfire_Dxp_Application_Visuals_ValueRenderers_ImageFromUrlRendererSettings.md)[Spotfire.Dxp.Application.Visuals.ValueRenderers Namespace](N_Spotfire_Dxp_Application_Visuals_ValueRenderers.md)