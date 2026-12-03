# ImageFromUrlRendererSettingsUrlTemplate Property

| ImageFromUrlRendererSettingsUrlTemplate Property | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Gets or sets the Url template.Namespace:[Spotfire.Dxp.Application.Visuals.ValueRenderers](N_Spotfire_Dxp_Application_Visuals_ValueRenderers.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[ImageFromUrlRendererSettings Class](T_Spotfire_Dxp_Application_Visuals_ValueRenderers_ImageFromUrlRendererSettings.md)[Spotfire.Dxp.Application.Visuals.ValueRenderers Namespace](N_Spotfire_Dxp_Application_Visuals_ValueRenderers.md)