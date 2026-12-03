# VisualizationGetActiveRanges Method

| VisualizationGetActiveRanges Method | Spotfire 15.1 API Reference |
| --- | --- |
Gets the active ranges for all features.Namespace:[Spotfire.Dxp.Application.Visuals](N_Spotfire_Dxp_Application_Visuals.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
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
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[Visualization Class](T_Spotfire_Dxp_Application_Visuals_Visualization.md)[Spotfire.Dxp.Application.Visuals Namespace](N_Spotfire_Dxp_Application_Visuals.md)