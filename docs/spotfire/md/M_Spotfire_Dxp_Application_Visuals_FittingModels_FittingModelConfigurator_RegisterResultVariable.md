# FittingModelConfiguratorRegisterResultVariable Method

| FittingModelConfiguratorRegisterResultVariable Method | Spotfire 15.1 API Reference |
| --- | --- |
Registers a new result variable with the fitting model.Namespace:[Spotfire.Dxp.Application.Visuals.FittingModels](N_Spotfire_Dxp_Application_Visuals_FittingModels.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public void RegisterResultVariable( string name, string description )
```

##### Parameters
nameType:SystemStringThe name.descriptionType:SystemStringThe description.
## Exceptions

---

| Exception | Condition |
| --- | --- |
| ArgumentException | Thrown if thenameis empty. |
| ArgumentNullException | Thrown if thenameisnull. |
| ArgumentNullException | Thrown if thedescriptionisnull. |

## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[FittingModelConfigurator Class](T_Spotfire_Dxp_Application_Visuals_FittingModels_FittingModelConfigurator.md)[Spotfire.Dxp.Application.Visuals.FittingModels Namespace](N_Spotfire_Dxp_Application_Visuals_FittingModels.md)