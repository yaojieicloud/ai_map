# FittingModelSupportsVisualConfigurationCore Method

| FittingModelSupportsVisualConfigurationCore Method | Spotfire 15.1 API Reference |
| --- | --- |
Tells whether a class implementing[FittingModel](T_Spotfire_Dxp_Application_Visuals_FittingModels_FittingModel.md)supports the specified[VisualContent](T_Spotfire_Dxp_Application_Visuals_VisualContent.md)instance.Namespace:[Spotfire.Dxp.Application.Visuals.FittingModels](N_Spotfire_Dxp_Application_Visuals_FittingModels.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
protected virtual bool SupportsVisualConfigurationCore( VisualContent visualContent, out string reasonForNotSupporting )
```

##### Parameters
visualContentType:[Spotfire.Dxp.Application.VisualsVisualContent](T_Spotfire_Dxp_Application_Visuals_VisualContent.md)The instance of[VisualContent](T_Spotfire_Dxp_Application_Visuals_VisualContent.md)to examine.reasonForNotSupportingType:SystemStringA localized message explaining why this[FittingModel](T_Spotfire_Dxp_Application_Visuals_FittingModels_FittingModel.md)instance does not support the[VisualContent](T_Spotfire_Dxp_Application_Visuals_VisualContent.md).
##### Return Value
Type:Booleantrueif the[VisualContent](T_Spotfire_Dxp_Application_Visuals_VisualContent.md)instance is supported; elsefalse.
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[FittingModel Class](T_Spotfire_Dxp_Application_Visuals_FittingModels_FittingModel.md)[Spotfire.Dxp.Application.Visuals.FittingModels Namespace](N_Spotfire_Dxp_Application_Visuals_FittingModels.md)