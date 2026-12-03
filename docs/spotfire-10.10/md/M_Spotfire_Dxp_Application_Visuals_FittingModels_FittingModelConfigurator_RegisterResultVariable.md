# FittingModelConfiguratorRegisterResultVariable Method

| FittingModelConfiguratorRegisterResultVariable Method | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Registers a new result variable with the fitting model.Namespace:[Spotfire.Dxp.Application.Visuals.FittingModels](N_Spotfire_Dxp_Application_Visuals_FittingModels.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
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
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[FittingModelConfigurator Class](T_Spotfire_Dxp_Application_Visuals_FittingModels_FittingModelConfigurator.md)[Spotfire.Dxp.Application.Visuals.FittingModels Namespace](N_Spotfire_Dxp_Application_Visuals_FittingModels.md)