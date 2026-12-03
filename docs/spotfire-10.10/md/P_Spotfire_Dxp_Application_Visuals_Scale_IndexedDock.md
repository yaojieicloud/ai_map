# ScaleIndexedDock Property

| ScaleIndexedDock Property | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Controls where an individual scale is displayed.Namespace:[Spotfire.Dxp.Application.Visuals](N_Spotfire_Dxp_Application_Visuals.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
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
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[Scale Class](T_Spotfire_Dxp_Application_Visuals_Scale.md)[Spotfire.Dxp.Application.Visuals Namespace](N_Spotfire_Dxp_Application_Visuals.md)