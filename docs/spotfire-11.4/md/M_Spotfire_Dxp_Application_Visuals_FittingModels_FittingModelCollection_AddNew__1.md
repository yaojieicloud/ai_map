# FittingModelCollectionAddNewT Method

| FittingModelCollectionAddNewT Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Adds a new fitting model of the specified type.Namespace:[Spotfire.Dxp.Application.Visuals.FittingModels](N_Spotfire_Dxp_Application_Visuals_FittingModels.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[FittingModelCollection Class](T_Spotfire_Dxp_Application_Visuals_FittingModels_FittingModelCollection.md)AddNew Overload[Spotfire.Dxp.Application.Visuals.FittingModels Namespace](N_Spotfire_Dxp_Application_Visuals_FittingModels.md)