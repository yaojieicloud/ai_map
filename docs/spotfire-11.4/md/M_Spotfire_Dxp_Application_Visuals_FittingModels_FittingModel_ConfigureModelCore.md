# FittingModelConfigureModelCore Method

| FittingModelConfigureModelCore Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Override this method to configure the fitting model.Namespace:[Spotfire.Dxp.Application.Visuals.FittingModels](N_Spotfire_Dxp_Application_Visuals_FittingModels.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[FittingModel Class](T_Spotfire_Dxp_Application_Visuals_FittingModels_FittingModel.md)[Spotfire.Dxp.Application.Visuals.FittingModels Namespace](N_Spotfire_Dxp_Application_Visuals_FittingModels.md)[FittingModelGetConfigureModelTriggerCore](M_Spotfire_Dxp_Application_Visuals_FittingModels_FittingModel_GetConfigureModelTriggerCore.md)