# LayerVisualizationAutoConfigureGeocoding Method

| LayerVisualizationAutoConfigureGeocoding Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Automatically configures geocoding for this layer by (optionally) attempting to apply column classification,

            (optionally) changing the geocoding axis expression, and then applying automatic geocoding hierarchies.Namespace:[Spotfire.Dxp.Application.Visuals.Maps](N_Spotfire_Dxp_Application_Visuals_Maps.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[LayerVisualization Class](T_Spotfire_Dxp_Application_Visuals_Maps_LayerVisualization.md)[Spotfire.Dxp.Application.Visuals.Maps Namespace](N_Spotfire_Dxp_Application_Visuals_Maps.md)