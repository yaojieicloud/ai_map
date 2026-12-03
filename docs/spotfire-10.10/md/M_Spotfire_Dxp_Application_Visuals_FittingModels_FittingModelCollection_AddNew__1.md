# FittingModelCollectionAddNewT Method

| FittingModelCollectionAddNewT Method | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Adds a new fitting model of the specified type.Namespace:[Spotfire.Dxp.Application.Visuals.FittingModels](N_Spotfire_Dxp_Application_Visuals_FittingModels.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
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
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[FittingModelCollection Class](T_Spotfire_Dxp_Application_Visuals_FittingModels_FittingModelCollection.md)AddNew Overload[Spotfire.Dxp.Application.Visuals.FittingModels Namespace](N_Spotfire_Dxp_Application_Visuals_FittingModels.md)