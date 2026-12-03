# VisualizationGetActiveRanges Method

| VisualizationGetActiveRanges Method | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Gets the active ranges for all features.Namespace:[Spotfire.Dxp.Application.Visuals](N_Spotfire_Dxp_Application_Visuals.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
protected virtual void GetActiveRanges( Axis target, IList<Range> rangePerFeature, bool usingFeatures, IList<bool> forcePositives )
```

##### Parameters
targetType:[Spotfire.Dxp.Application.VisualsAxis](T_Spotfire_Dxp_Application_Visuals_Axis.md)The axis.rangePerFeatureType:System.Collections.GenericIList[Range](T_Spotfire_Dxp_Data_Range.md)A list of ranges, one per feature, that should be updated by this method.

            When features are not used, element 0 corresponds to the only "feature".usingFeaturesType:SystemBooleanset totrueif features are used.forcePositivesType:System.Collections.GenericIListBooleanBooleans determining whether to only allow positive values, per feature.
## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[Visualization Class](T_Spotfire_Dxp_Application_Visuals_Visualization.md)[Spotfire.Dxp.Application.Visuals Namespace](N_Spotfire_Dxp_Application_Visuals.md)