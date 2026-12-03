# VisualizationDataMarkingReference Property

| VisualizationDataMarkingReference Property | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Gets or sets the marking selection used to mark markers in the visualization.Namespace:[Spotfire.Dxp.Application.Visuals](N_Spotfire_Dxp_Application_Visuals.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public DataMarkingSelection MarkingReference { get; set; }
```

##### Property Value
Type:[DataMarkingSelection](T_Spotfire_Dxp_Data_DataMarkingSelection.md)The marking reference. Can benull.
## Remarks

---
If the marking reference is set tonull(the default), no marking will be displayed

            in the visualization, and the user cannot mark anything.
Note that if the marking reference is also present in Filterings, the user will not be able to mark anything either.

## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[VisualizationData Class](T_Spotfire_Dxp_Application_Visuals_VisualizationData.md)[Spotfire.Dxp.Application.Visuals Namespace](N_Spotfire_Dxp_Application_Visuals.md)