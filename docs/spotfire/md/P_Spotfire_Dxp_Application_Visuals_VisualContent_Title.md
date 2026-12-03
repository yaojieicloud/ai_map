# VisualContentTitle Property

| VisualContentTitle Property | Spotfire 15.1 API Reference |
| --- | --- |
Gets or sets the Visual's title.Namespace:[Spotfire.Dxp.Application.Visuals](N_Spotfire_Dxp_Application_Visuals.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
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
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[VisualContent Class](T_Spotfire_Dxp_Application_Visuals_VisualContent.md)[Spotfire.Dxp.Application.Visuals Namespace](N_Spotfire_Dxp_Application_Visuals.md)