# VisualizationDataUseActiveFiltering Property

| VisualizationDataUseActiveFiltering Property | Spotfire 15.1 API Reference |
| --- | --- |
Gets or sets a value indicating whether to use the filtering from the page's filter panel or not.Namespace:[Spotfire.Dxp.Application.Visuals](N_Spotfire_Dxp_Application_Visuals.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public bool UseActiveFiltering { get; set; }
```

##### Property Value
Type:Booleantrueif active filtering is to be used; otherwise,false.
## Remarks

---
This istrueby default. By setting it tofalse, the visualization

            data is no longer filtered by the filter panel, only explicitly by the selections defined by[Filterings](P_Spotfire_Dxp_Application_Visuals_VisualizationData_Filterings.md).
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[VisualizationData Class](T_Spotfire_Dxp_Application_Visuals_VisualizationData.md)[Spotfire.Dxp.Application.Visuals Namespace](N_Spotfire_Dxp_Application_Visuals.md)