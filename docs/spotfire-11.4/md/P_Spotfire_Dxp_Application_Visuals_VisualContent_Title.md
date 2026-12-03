# VisualContentTitle Property

| VisualContentTitle Property | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Gets or sets the Visual's title.Namespace:[Spotfire.Dxp.Application.Visuals](N_Spotfire_Dxp_Application_Visuals.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[VisualContent Class](T_Spotfire_Dxp_Application_Visuals_VisualContent.md)[Spotfire.Dxp.Application.Visuals Namespace](N_Spotfire_Dxp_Application_Visuals.md)