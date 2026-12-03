# ReferenceLayerEvaluationModes Property

| ReferenceLayerEvaluationModes Property | Spotfire 15.1 API Reference |
| --- | --- |
Gets or sets the evaluation modes, describing which axes to group by.

            The grouping expressions used on the X, Color and Trellis axes are defined

            by the corresponding axis in the parent visualization. However, the X and

            Color expressions can be overridden by the[XAxis](P_Spotfire_Dxp_Application_Visuals_ReferenceElements_ReferenceLayer_XAxis.md)and[ColorAxis](P_Spotfire_Dxp_Application_Visuals_ReferenceElements_ReferenceLayer_ColorAxis.md)owned by a[ReferenceLayer](T_Spotfire_Dxp_Application_Visuals_ReferenceElements_ReferenceLayer.md)instance.

            Additional grouping can be achieved by using the[ElementByAxis](P_Spotfire_Dxp_Application_Visuals_ReferenceElements_ReferenceLayer_ElementByAxis.md)which is unrelated

            to the evaluation modes.Namespace:[Spotfire.Dxp.Application.Visuals.ReferenceElements](N_Spotfire_Dxp_Application_Visuals_ReferenceElements.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public ReferenceValueEvaluationModes EvaluationModes { get; set; }
```

##### Property Value
Type:[ReferenceValueEvaluationModes](T_Spotfire_Dxp_Application_Visuals_ReferenceElements_ReferenceValueEvaluationModes.md)
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6
## See Also

---

##### Reference
[ReferenceLayer Class](T_Spotfire_Dxp_Application_Visuals_ReferenceElements_ReferenceLayer.md)[Spotfire.Dxp.Application.Visuals.ReferenceElements Namespace](N_Spotfire_Dxp_Application_Visuals_ReferenceElements.md)