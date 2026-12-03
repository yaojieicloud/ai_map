# ScatterPlot3DLabelColumn Property

| ScatterPlot3DLabelColumn Property | Spotfire 15.1 API Reference |
| --- | --- |
Gets the label column, that is, an object whose expression controls what is 

            displayed in the marker labels in the plot.Namespace:[Spotfire.Dxp.Application.Visuals](N_Spotfire_Dxp_Application_Visuals.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public LabelColumn LabelColumn { get; }
```

##### Property Value
Type:[LabelColumn](T_Spotfire_Dxp_Application_Visuals_LabelColumn.md)The label column.
## Remarks

---
When the[Expression](P_Spotfire_Dxp_Application_Visuals_ExpressionColumn_Expression.md)property on this object is set to an empty expression, no marker

            labels are generated.
When set to a non-empty expression, the subset of that markers that will have labels is controlled by the LabelVisibility property.

## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[ScatterPlot3D Class](T_Spotfire_Dxp_Application_Visuals_ScatterPlot3D.md)[Spotfire.Dxp.Application.Visuals Namespace](N_Spotfire_Dxp_Application_Visuals.md)