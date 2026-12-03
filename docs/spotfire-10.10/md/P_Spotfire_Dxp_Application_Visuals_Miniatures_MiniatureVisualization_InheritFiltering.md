# MiniatureVisualizationInheritFiltering Property

| MiniatureVisualizationInheritFiltering Property | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Gets or sets a value indicating whether filtering behavior is inherited from the owner of this visualization.

            It is only used in the case where the owner has filtering settings, i.e. when the owner os a graphical table.Namespace:[Spotfire.Dxp.Application.Visuals.Miniatures](N_Spotfire_Dxp_Application_Visuals_Miniatures.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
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
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[MiniatureVisualization Class](T_Spotfire_Dxp_Application_Visuals_Miniatures_MiniatureVisualization.md)[Spotfire.Dxp.Application.Visuals.Miniatures Namespace](N_Spotfire_Dxp_Application_Visuals_Miniatures.md)