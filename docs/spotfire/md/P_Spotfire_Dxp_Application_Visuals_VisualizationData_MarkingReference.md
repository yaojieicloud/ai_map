# VisualizationDataMarkingReference Property

| VisualizationDataMarkingReference Property | Spotfire 15.1 API Reference |
| --- | --- |
Gets or sets the marking selection used to mark markers in the visualization.Namespace:[Spotfire.Dxp.Application.Visuals](N_Spotfire_Dxp_Application_Visuals.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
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
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[VisualizationData Class](T_Spotfire_Dxp_Application_Visuals_VisualizationData.md)[Spotfire.Dxp.Application.Visuals Namespace](N_Spotfire_Dxp_Application_Visuals.md)