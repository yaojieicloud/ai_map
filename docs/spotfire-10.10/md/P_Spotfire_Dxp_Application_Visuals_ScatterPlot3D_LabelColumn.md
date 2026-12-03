# ScatterPlot3DLabelColumn Property

| ScatterPlot3DLabelColumn Property | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Gets the label column, that is, an object whose expression controls what is 

            displayed in the marker labels in the plot.Namespace:[Spotfire.Dxp.Application.Visuals](N_Spotfire_Dxp_Application_Visuals.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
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
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[ScatterPlot3D Class](T_Spotfire_Dxp_Application_Visuals_ScatterPlot3D.md)[Spotfire.Dxp.Application.Visuals Namespace](N_Spotfire_Dxp_Application_Visuals.md)