# MiniatureVisualizationInheritFiltering Property

| MiniatureVisualizationInheritFiltering Property | Spotfire 15.1 API Reference |
| --- | --- |
Gets or sets a value indicating whether filtering behavior is inherited from the owner of this visualization.

            It is only used in the case where the owner has filtering settings, i.e. when the owner os a graphical table.Namespace:[Spotfire.Dxp.Application.Visuals.Miniatures](N_Spotfire_Dxp_Application_Visuals_Miniatures.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public bool InheritFiltering { get; set; }
```

##### Property Value
Type:Booleantrueif filtering should be inherited; otherwise,false.
## Remarks

---
When filtering is inherited, the filtering settings under the Data property of this node is not used.
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[MiniatureVisualization Class](T_Spotfire_Dxp_Application_Visuals_Miniatures_MiniatureVisualization.md)[Spotfire.Dxp.Application.Visuals.Miniatures Namespace](N_Spotfire_Dxp_Application_Visuals_Miniatures.md)