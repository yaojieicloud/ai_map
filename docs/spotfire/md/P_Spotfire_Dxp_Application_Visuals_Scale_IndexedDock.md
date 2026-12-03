# ScaleIndexedDock Property

| ScaleIndexedDock Property | Spotfire 15.1 API Reference |
| --- | --- |
Controls where an individual scale is displayed.Namespace:[Spotfire.Dxp.Application.Visuals](N_Spotfire_Dxp_Application_Visuals.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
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
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[Scale Class](T_Spotfire_Dxp_Application_Visuals_Scale.md)[Spotfire.Dxp.Application.Visuals Namespace](N_Spotfire_Dxp_Application_Visuals.md)