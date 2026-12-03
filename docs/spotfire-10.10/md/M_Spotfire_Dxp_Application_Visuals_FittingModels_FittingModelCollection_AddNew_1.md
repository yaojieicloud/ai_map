# FittingModelCollectionAddNew Method (Type)

| FittingModelCollectionAddNew Method (Type) | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Adds a new fitting model of the specified type.Namespace:[Spotfire.Dxp.Application.Visuals.FittingModels](N_Spotfire_Dxp_Application_Visuals_FittingModels.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public FittingModel AddNew( Type fittingModelType )
```

##### Parameters
fittingModelTypeType:SystemTypeThe type of the fitting model.
##### Return Value
Type:[FittingModel](T_Spotfire_Dxp_Application_Visuals_FittingModels_FittingModel.md)The newly created fitting model.
## Exceptions

---

| Exception | Condition |
| --- | --- |
| InvalidOperationException | Thrown if no factory is found for the type. |

## Examples

---
The following example shows how to add a StraightLineFittingModel from a Type.C#
```csharp
ScatterPlot plot = ...; FittingModel fittingModel = plot.FittingModels.AddNew(typeof(StraightLineFittingModel));
```

## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[FittingModelCollection Class](T_Spotfire_Dxp_Application_Visuals_FittingModels_FittingModelCollection.md)AddNew Overload[Spotfire.Dxp.Application.Visuals.FittingModels Namespace](N_Spotfire_Dxp_Application_Visuals_FittingModels.md)