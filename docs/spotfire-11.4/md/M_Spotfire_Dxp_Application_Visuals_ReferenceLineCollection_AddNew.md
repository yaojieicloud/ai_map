# ReferenceLineCollectionAddNew Method

| ReferenceLineCollectionAddNew Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |

Note: This API is now obsolete.
Adds a reference line based on a given expression.Namespace:[Spotfire.Dxp.Application.Visuals](N_Spotfire_Dxp_Application_Visuals.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
[ObsoleteAttribute("Use FittingModels instead.")] public ReferenceLine AddNew( ScaleAxis axis, string expression )
```

##### Parameters
axisType:[Spotfire.Dxp.Application.VisualsScaleAxis](T_Spotfire_Dxp_Application_Visuals_ScaleAxis.md)The axis on which the line will be rendered. Currenly only axesXandYare supported.expressionType:SystemStringThe expression for the reference line.
##### Return Value
Type:[ReferenceLine](T_Spotfire_Dxp_Application_Visuals_ReferenceLine.md)The newly created[ReferenceLine](T_Spotfire_Dxp_Application_Visuals_ReferenceLine.md)object.
## Exceptions

---

| Exception | Condition |
| --- | --- |
| ArgumentNullException | either of the parameters isnull. |
| ArgumentException | expressionis empty or ifaxisdoes not belong to the plot which this call is being made on. |
| [ExpressionException](T_Spotfire_Dxp_Data_Exceptions_ExpressionException.md) | expressionis not valid, for example it refers to an axis other thanaxisit does not return a numeric result. |

## Examples

---
To add an average line based on the average of the Y axis, call:C#
```csharp
myPlot.ReferenceLines.Items.AddNew(myPlot.YAxis, "Avg([Y])");
```

## Version Information

---

##### 
Obsolete (compiler warning) in 11.4Obsolete (compiler warning) in 11.3Obsolete (compiler warning) in 11.2Obsolete (compiler warning) in 11.1Obsolete (compiler warning) in 11.0Obsolete (compiler warning) in 10.10Obsolete (compiler warning) in 7.11
## See Also

---

##### Reference
[ReferenceLineCollection Class](T_Spotfire_Dxp_Application_Visuals_ReferenceLineCollection.md)[Spotfire.Dxp.Application.Visuals Namespace](N_Spotfire_Dxp_Application_Visuals.md)