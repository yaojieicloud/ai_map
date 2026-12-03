# ReferenceCurveFittingModelDataTableEnabled Property

| ReferenceCurveFittingModelDataTableEnabled Property | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Gets a value indicating whether the reference curve model uses a data table for looking up values.Namespace:[Spotfire.Dxp.Application.Visuals.FittingModels](N_Spotfire_Dxp_Application_Visuals_FittingModels.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
public bool DataTableEnabled { get; }
```

##### Property Value
Type:Booleantrueif the model uses data table lookup; otherwise,false.
## Remarks

---
Specifying either[ReferenceCurveFromTableFittingModel](F_Spotfire_Dxp_Application_Visuals_FittingModels_FittingModelTypeIdentifiers_ReferenceCurveFromTableFittingModel.md)or[ReferenceCurveFittingModel](F_Spotfire_Dxp_Application_Visuals_FittingModels_FittingModelTypeIdentifiers_ReferenceCurveFittingModel.md)when the model is created sets this property totrueandfalse, respectively.
## Version Information

---

##### 
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[ReferenceCurveFittingModel Class](T_Spotfire_Dxp_Application_Visuals_FittingModels_ReferenceCurveFittingModel.md)[Spotfire.Dxp.Application.Visuals.FittingModels Namespace](N_Spotfire_Dxp_Application_Visuals_FittingModels.md)