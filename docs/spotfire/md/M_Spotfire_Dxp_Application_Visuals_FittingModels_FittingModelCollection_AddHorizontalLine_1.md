# FittingModelCollectionAddHorizontalLine Method (String)

| FittingModelCollectionAddHorizontalLine Method (String) | Spotfire 15.1 API Reference |
| --- | --- |
Adds a horizontal reference line. The position of the line is defined by

            the specified expression, for example "Avg(y)" or "1000.0".Namespace:[Spotfire.Dxp.Application.Visuals.FittingModels](N_Spotfire_Dxp_Application_Visuals_FittingModels.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public ReferenceLineFittingModel AddHorizontalLine( string expression )
```

##### Parameters
expressionType:SystemStringThe expression defining the position of the line.
##### Return Value
Type:[ReferenceLineFittingModel](T_Spotfire_Dxp_Application_Visuals_FittingModels_ReferenceLineFittingModel.md)A[ReferenceLineFittingModel](T_Spotfire_Dxp_Application_Visuals_FittingModels_ReferenceLineFittingModel.md).
## Exceptions

---

| Exception | Condition |
| --- | --- |
| ArgumentNullException | Thrown if the expression isnull. |

## Examples

---
The following example shows how to add a horizontal average line.C#
```csharp
ScatterPlot plot = ...; ReferenceLineFittingModel horizontal = plot.FittingModels.AddHorizontalLine("Avg([Y])");
```

## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[FittingModelCollection Class](T_Spotfire_Dxp_Application_Visuals_FittingModels_FittingModelCollection.md)AddHorizontalLine Overload[Spotfire.Dxp.Application.Visuals.FittingModels Namespace](N_Spotfire_Dxp_Application_Visuals_FittingModels.md)