# FittingModelSupportsVisualConfigurationCore Method

| FittingModelSupportsVisualConfigurationCore Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Tells whether a class implementing[FittingModel](T_Spotfire_Dxp_Application_Visuals_FittingModels_FittingModel.md)supports the specified[VisualContent](T_Spotfire_Dxp_Application_Visuals_VisualContent.md)instance.Namespace:[Spotfire.Dxp.Application.Visuals.FittingModels](N_Spotfire_Dxp_Application_Visuals_FittingModels.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[FittingModel Class](T_Spotfire_Dxp_Application_Visuals_FittingModels_FittingModel.md)[Spotfire.Dxp.Application.Visuals.FittingModels Namespace](N_Spotfire_Dxp_Application_Visuals_FittingModels.md)