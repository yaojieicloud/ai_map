# FittingModelCollectionAddNewT Method

| FittingModelCollectionAddNewT Method | Spotfire 15.1 API Reference |
| --- | --- |
Adds a new fitting model of the specified type.Namespace:[Spotfire.Dxp.Application.Visuals.FittingModels](N_Spotfire_Dxp_Application_Visuals_FittingModels.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public T AddNew<T>() where T : FittingModel
```

##### Type Parameters
TThe type of fitting model.
##### Return Value
Type:T
## Examples

---
The following example shows how to add a typed StraightLineFittingModel.C#
```csharp
ScatterPlot plot = ...; StraightLineFittingModel straightLineFittingModel = plot.FittingModels.AddNew<StraightLineFittingModel>());
```

## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[FittingModelCollection Class](T_Spotfire_Dxp_Application_Visuals_FittingModels_FittingModelCollection.md)AddNew Overload[Spotfire.Dxp.Application.Visuals.FittingModels Namespace](N_Spotfire_Dxp_Application_Visuals_FittingModels.md)