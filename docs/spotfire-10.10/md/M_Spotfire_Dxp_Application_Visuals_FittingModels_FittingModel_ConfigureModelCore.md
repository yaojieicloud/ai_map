# FittingModelConfigureModelCore Method

| FittingModelConfigureModelCore Method | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Override this method to configure the fitting model.Namespace:[Spotfire.Dxp.Application.Visuals.FittingModels](N_Spotfire_Dxp_Application_Visuals_FittingModels.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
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
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[FittingModel Class](T_Spotfire_Dxp_Application_Visuals_FittingModels_FittingModel.md)[Spotfire.Dxp.Application.Visuals.FittingModels Namespace](N_Spotfire_Dxp_Application_Visuals_FittingModels.md)[FittingModelGetConfigureModelTriggerCore](M_Spotfire_Dxp_Application_Visuals_FittingModels_FittingModel_GetConfigureModelTriggerCore.md)