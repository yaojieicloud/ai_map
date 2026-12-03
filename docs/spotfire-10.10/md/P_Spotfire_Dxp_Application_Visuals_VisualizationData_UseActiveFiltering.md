# VisualizationDataUseActiveFiltering Property

| VisualizationDataUseActiveFiltering Property | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Gets or sets a value indicating whether to use the filtering from the page's filter panel or not.Namespace:[Spotfire.Dxp.Application.Visuals](N_Spotfire_Dxp_Application_Visuals.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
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
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[VisualizationData Class](T_Spotfire_Dxp_Application_Visuals_VisualizationData.md)[Spotfire.Dxp.Application.Visuals Namespace](N_Spotfire_Dxp_Application_Visuals.md)