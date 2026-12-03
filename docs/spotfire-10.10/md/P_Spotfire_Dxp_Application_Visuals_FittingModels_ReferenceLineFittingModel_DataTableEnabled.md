# ReferenceLineFittingModelDataTableEnabled Property

| ReferenceLineFittingModelDataTableEnabled Property | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Gets a value indicating whether this reference line uses a data table for looking up values.Namespace:[Spotfire.Dxp.Application.Visuals.FittingModels](N_Spotfire_Dxp_Application_Visuals_FittingModels.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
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
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[ReferenceLineFittingModel Class](T_Spotfire_Dxp_Application_Visuals_FittingModels_ReferenceLineFittingModel.md)[Spotfire.Dxp.Application.Visuals.FittingModels Namespace](N_Spotfire_Dxp_Application_Visuals_FittingModels.md)