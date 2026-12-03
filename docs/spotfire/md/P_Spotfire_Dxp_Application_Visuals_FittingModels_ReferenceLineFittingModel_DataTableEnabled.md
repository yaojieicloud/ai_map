# ReferenceLineFittingModelDataTableEnabled Property

| ReferenceLineFittingModelDataTableEnabled Property | Spotfire 15.1 API Reference |
| --- | --- |
Gets a value indicating whether this reference line uses a data table for looking up values.Namespace:[Spotfire.Dxp.Application.Visuals.FittingModels](N_Spotfire_Dxp_Application_Visuals_FittingModels.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public bool DataTableEnabled { get; }
```

##### Property Value
Type:Booleantrueif this reference line uses data table lookup; otherwise,false.
## Remarks

---
Specifying either[ReferenceLineFromTableFittingModel](F_Spotfire_Dxp_Application_Visuals_FittingModels_FittingModelTypeIdentifiers_ReferenceLineFromTableFittingModel.md)or[ReferenceLineFittingModel](F_Spotfire_Dxp_Application_Visuals_FittingModels_FittingModelTypeIdentifiers_ReferenceLineFittingModel.md)when the model is created sets this property totrueandfalse, respectively.
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[ReferenceLineFittingModel Class](T_Spotfire_Dxp_Application_Visuals_FittingModels_ReferenceLineFittingModel.md)[Spotfire.Dxp.Application.Visuals.FittingModels Namespace](N_Spotfire_Dxp_Application_Visuals_FittingModels.md)