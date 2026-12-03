# VisualContentTitle Property

| VisualContentTitle Property | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Gets or sets the Visual's title.Namespace:[Spotfire.Dxp.Application.Visuals](N_Spotfire_Dxp_Application_Visuals.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public string Title { get; set; }
```

##### Property Value
Type:StringThe title.
## Exceptions

---

| Exception | Condition |
| --- | --- |
| ArgumentNullException | Thrown if trying to set Title tonull. |

## Remarks

---
Note that for[LayerVisualization](T_Spotfire_Dxp_Application_Visuals_Maps_LayerVisualization.md)instances, you should use the

            Title property of the owning[MapChartLayer](T_Spotfire_Dxp_Application_Visuals_Maps_MapChartLayer.md)instead.
## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[VisualContent Class](T_Spotfire_Dxp_Application_Visuals_VisualContent.md)[Spotfire.Dxp.Application.Visuals Namespace](N_Spotfire_Dxp_Application_Visuals.md)