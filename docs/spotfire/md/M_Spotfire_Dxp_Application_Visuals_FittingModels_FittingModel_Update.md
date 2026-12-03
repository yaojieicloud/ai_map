# FittingModelUpdate Method

| FittingModelUpdate Method | Spotfire 15.1 API Reference |
| --- | --- |
Forces an update of this fitting model. Only allowed if[ManualUpdate](P_Spotfire_Dxp_Application_Visuals_FittingModels_FittingModel_ManualUpdate.md)is set totrue.Namespace:[Spotfire.Dxp.Application.Visuals.FittingModels](N_Spotfire_Dxp_Application_Visuals_FittingModels.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public void Update()
```

## Exceptions

---

| Exception | Condition |
| --- | --- |
| InvalidOperationException | Thrown if[ManualUpdate](P_Spotfire_Dxp_Application_Visuals_FittingModels_FittingModel_ManualUpdate.md)is set tofalse. |
| [CanceledException](T_Spotfire_Dxp_Framework_ApplicationModel_CanceledException.md) | Thrown if the update is canceled by the user. |

## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[FittingModel Class](T_Spotfire_Dxp_Application_Visuals_FittingModels_FittingModel.md)[Spotfire.Dxp.Application.Visuals.FittingModels Namespace](N_Spotfire_Dxp_Application_Visuals_FittingModels.md)