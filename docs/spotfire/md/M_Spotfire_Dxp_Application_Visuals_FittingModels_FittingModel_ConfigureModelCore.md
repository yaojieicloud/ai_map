# FittingModelConfigureModelCore Method

| FittingModelConfigureModelCore Method | Spotfire 15.1 API Reference |
| --- | --- |
Override this method to configure the fitting model.Namespace:[Spotfire.Dxp.Application.Visuals.FittingModels](N_Spotfire_Dxp_Application_Visuals_FittingModels.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
protected abstract void ConfigureModelCore( FittingModelConfigurator configurator )
```

##### Parameters
configuratorType:[Spotfire.Dxp.Application.Visuals.FittingModelsFittingModelConfigurator](T_Spotfire_Dxp_Application_Visuals_FittingModels_FittingModelConfigurator.md)The configurator.
## Remarks

---
The fitting model is configured by adding result variables

            and setting the expressions and details for curves and points.
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[FittingModel Class](T_Spotfire_Dxp_Application_Visuals_FittingModels_FittingModel.md)[Spotfire.Dxp.Application.Visuals.FittingModels Namespace](N_Spotfire_Dxp_Application_Visuals_FittingModels.md)[FittingModelGetConfigureModelTriggerCore](M_Spotfire_Dxp_Application_Visuals_FittingModels_FittingModel_GetConfigureModelTriggerCore.md)