# MiniatureVisualizationInheritFiltering Property

| MiniatureVisualizationInheritFiltering Property | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Gets or sets a value indicating whether filtering behavior is inherited from the owner of this visualization.

            It is only used in the case where the owner has filtering settings, i.e. when the owner os a graphical table.Namespace:[Spotfire.Dxp.Application.Visuals.Miniatures](N_Spotfire_Dxp_Application_Visuals_Miniatures.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[MiniatureVisualization Class](T_Spotfire_Dxp_Application_Visuals_Miniatures_MiniatureVisualization.md)[Spotfire.Dxp.Application.Visuals.Miniatures Namespace](N_Spotfire_Dxp_Application_Visuals_Miniatures.md)