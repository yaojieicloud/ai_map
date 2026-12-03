# ScaleIndexedDock Property

| ScaleIndexedDock Property | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Controls where an individual scale is displayed.Namespace:[Spotfire.Dxp.Application.Visuals](N_Spotfire_Dxp_Application_Visuals.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
public IndexedScaleDock IndexedDock { get; }
```

##### Property Value
Type:[IndexedScaleDock](T_Spotfire_Dxp_Application_Visuals_IndexedScaleDock.md)
## Examples

---
The following example snippet shows how to put the scale for Cost on the near (left or bottom) side.C#
```csharp
lineChart.YAxis.Scale.IndexedDock["Cost"] = ScaleDock.Near;
```

## Version Information

---

##### 
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[Scale Class](T_Spotfire_Dxp_Application_Visuals_Scale.md)[Spotfire.Dxp.Application.Visuals Namespace](N_Spotfire_Dxp_Application_Visuals.md)