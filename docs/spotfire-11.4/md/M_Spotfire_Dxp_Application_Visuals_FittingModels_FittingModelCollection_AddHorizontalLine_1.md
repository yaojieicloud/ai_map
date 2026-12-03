# FittingModelCollectionAddHorizontalLine Method (String)

| FittingModelCollectionAddHorizontalLine Method (String) | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Adds a horizontal reference line. The position of the line is defined by

            the specified expression, for example "Avg(y)" or "1000.0".Namespace:[Spotfire.Dxp.Application.Visuals.FittingModels](N_Spotfire_Dxp_Application_Visuals_FittingModels.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[FittingModelCollection Class](T_Spotfire_Dxp_Application_Visuals_FittingModels_FittingModelCollection.md)AddHorizontalLine Overload[Spotfire.Dxp.Application.Visuals.FittingModels Namespace](N_Spotfire_Dxp_Application_Visuals_FittingModels.md)