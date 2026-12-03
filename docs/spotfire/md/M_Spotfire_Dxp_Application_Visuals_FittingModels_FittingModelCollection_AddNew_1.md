# FittingModelCollectionAddNew Method (Type)

| FittingModelCollectionAddNew Method (Type) | Spotfire 15.1 API Reference |
| --- | --- |
Adds a new fitting model of the specified type.Namespace:[Spotfire.Dxp.Application.Visuals.FittingModels](N_Spotfire_Dxp_Application_Visuals_FittingModels.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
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
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[FittingModelCollection Class](T_Spotfire_Dxp_Application_Visuals_FittingModels_FittingModelCollection.md)AddNew Overload[Spotfire.Dxp.Application.Visuals.FittingModels Namespace](N_Spotfire_Dxp_Application_Visuals_FittingModels.md)