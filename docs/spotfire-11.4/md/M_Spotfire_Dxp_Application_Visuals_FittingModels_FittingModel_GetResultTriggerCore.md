# FittingModelGetResultTriggerCore Method

| FittingModelGetResultTriggerCore Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Method called by the framework to get a[Trigger](T_Spotfire_Dxp_Framework_DocumentModel_Trigger.md)that fires when the results become invalid.

            Subclasses should override this method if they declare properties that affect the result.Namespace:[Spotfire.Dxp.Application.Visuals.FittingModels](N_Spotfire_Dxp_Application_Visuals_FittingModels.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
protected virtual Trigger GetResultTriggerCore()
```

##### Return Value
Type:[Trigger](T_Spotfire_Dxp_Framework_DocumentModel_Trigger.md)Default implementation returns a trigger that never fires.
## Version Information

---

##### 
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[FittingModel Class](T_Spotfire_Dxp_Application_Visuals_FittingModels_FittingModel.md)[Spotfire.Dxp.Application.Visuals.FittingModels Namespace](N_Spotfire_Dxp_Application_Visuals_FittingModels.md)