# FittingModelLimitToMarking Property

| FittingModelLimitToMarking Property | Spotfire 15.1 API Reference |
| --- | --- |
Gets or sets a value indicating whether the fitting model should only include marked data when fitting.

            Whentruethe active marking from the owning visual will limit the data used to perform the curve fit.

            Note that for some fitting model that don't use the visualization data, this property has no effect.Namespace:[Spotfire.Dxp.Application.Visuals.FittingModels](N_Spotfire_Dxp_Application_Visuals_FittingModels.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public bool LimitToMarking { get; set; }
```

##### Property Value
Type:Boolean
## Version Information

---

##### 
Supported in: 15.1, 15.0
## See Also

---

##### Reference
[FittingModel Class](T_Spotfire_Dxp_Application_Visuals_FittingModels_FittingModel.md)[Spotfire.Dxp.Application.Visuals.FittingModels Namespace](N_Spotfire_Dxp_Application_Visuals_FittingModels.md)