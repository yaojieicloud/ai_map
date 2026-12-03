# LayerVisualizationAutoConfigureGeocoding Method

| LayerVisualizationAutoConfigureGeocoding Method | Spotfire 15.1 API Reference |
| --- | --- |
Automatically configures geocoding for this layer by (optionally) attempting to apply column classification,

            (optionally) changing the geocoding axis expression, and then applying automatic geocoding hierarchies.Namespace:[Spotfire.Dxp.Application.Visuals.Maps](N_Spotfire_Dxp_Application_Visuals_Maps.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public bool AutoConfigureGeocoding( bool forceAutoload, bool allowChangeAxisExpression, bool applyColumnClassification )
```

##### Parameters
forceAutoloadType:SystemBooleanForce automatic loading of geocoding tables from the library.allowChangeAxisExpressionType:SystemBooleantruec> if the geocoding axis expression is allowed to be changed by automatic geocoding.applyColumnClassificationType:SystemBooleanIf set totrue, automatic column classification is applied.
##### Return Value
Type:Booleantrueif geocoding was applied to the layer,falseotherwise.
## Remarks

---
This will attempt to configure geocoding with reasonable defaults. The behavior

            may change in future releases.
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[LayerVisualization Class](T_Spotfire_Dxp_Application_Visuals_Maps_LayerVisualization.md)[Spotfire.Dxp.Application.Visuals.Maps Namespace](N_Spotfire_Dxp_Application_Visuals_Maps.md)