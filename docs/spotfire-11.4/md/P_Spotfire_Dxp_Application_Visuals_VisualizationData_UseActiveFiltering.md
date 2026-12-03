# VisualizationDataUseActiveFiltering Property

| VisualizationDataUseActiveFiltering Property | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Gets or sets a value indicating whether to use the filtering from the page's filter panel or not.Namespace:[Spotfire.Dxp.Application.Visuals](N_Spotfire_Dxp_Application_Visuals.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[VisualizationData Class](T_Spotfire_Dxp_Application_Visuals_VisualizationData.md)[Spotfire.Dxp.Application.Visuals Namespace](N_Spotfire_Dxp_Application_Visuals.md)