# HeatMapNormalization Class

| HeatMapNormalization Class | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Base class for[HeatMap](T_Spotfire_Dxp_Application_Visuals_HeatMap.md)normalization.
## Inheritance Hierarchy

---
SystemObjectSpotfire.Dxp.Application.VisualsHeatMapNormalizationMore...Namespace:[Spotfire.Dxp.Application.Visuals](N_Spotfire_Dxp_Application_Visuals.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
[SerializableAttribute] [PersistenceVersionAttribute(6, 0)] public abstract class HeatMapNormalization : ISerializable
```

The HeatMapNormalization type exposes the following members.

## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | [CreateMeanNormalization](M_Spotfire_Dxp_Application_Visuals_HeatMapNormalization_CreateMeanNormalization.md) | Creates a Mean normalization. |
|   | [CreatePercentileNormalization](M_Spotfire_Dxp_Application_Visuals_HeatMapNormalization_CreatePercentileNormalization.md) | Creates a Percentile normalization. |
|   | [CreateScaleBetween0And1Normalization](M_Spotfire_Dxp_Application_Visuals_HeatMapNormalization_CreateScaleBetween0And1Normalization.md) | Creates a scale between 0 and 1 normalization. |
|   | [CreateStandardDeviationNormalization](M_Spotfire_Dxp_Application_Visuals_HeatMapNormalization_CreateStandardDeviationNormalization.md) | Creates a Standard Deviation normalization. |
|   | [CreateSubtractMeanNormalization](M_Spotfire_Dxp_Application_Visuals_HeatMapNormalization_CreateSubtractMeanNormalization.md) | Creates a Subtract Mean normalization. |
|   | [CreateSubtractMedianNormalization](M_Spotfire_Dxp_Application_Visuals_HeatMapNormalization_CreateSubtractMedianNormalization.md) | Creates a Subtract Median normalization. |
|   | [CreateTrimmedMeanNormalization](M_Spotfire_Dxp_Application_Visuals_HeatMapNormalization_CreateTrimmedMeanNormalization.md) | Creates the Trimmed Mean normalization. |
|   | [CreateZScoreCalculationNormalization](M_Spotfire_Dxp_Application_Visuals_HeatMapNormalization_CreateZScoreCalculationNormalization.md) | Creates a Z score calculation normalization. |
|   | Equals | Determines whether the specified Object is equal to the current Object.(Inherited fromObject.) |
|   | Finalize | Allows an object to try to free resources and perform other cleanup operations before it is reclaimed by garbage collection.(Inherited fromObject.) |
|   | GetHashCode | Serves as a hash function for a particular type.(Inherited fromObject.) |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | MemberwiseClone | Creates a shallow copy of the current Object.(Inherited fromObject.) |
|   | ToString | Returns a string that represents the current object.(Inherited fromObject.) |
Top
## Explicit Interface Implementations

---

|   | Name | Description |
| --- | --- | --- |
|   | [ISerializableGetObjectData](M_Spotfire_Dxp_Application_Visuals_HeatMapNormalization_System_Runtime_Serialization_ISerializable_GetObjectData.md) | Implements ISerializable. |
Top
## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[Spotfire.Dxp.Application.Visuals Namespace](N_Spotfire_Dxp_Application_Visuals.md)
## Inheritance Hierarchy

---
SystemObjectSpotfire.Dxp.Application.VisualsHeatMapNormalization[Spotfire.Dxp.Application.VisualsHeatMapNormalizationMean](T_Spotfire_Dxp_Application_Visuals_HeatMapNormalizationMean.md)[Spotfire.Dxp.Application.VisualsHeatMapNormalizationPercentile](T_Spotfire_Dxp_Application_Visuals_HeatMapNormalizationPercentile.md)[Spotfire.Dxp.Application.VisualsHeatMapNormalizationScaleBetween0And1](T_Spotfire_Dxp_Application_Visuals_HeatMapNormalizationScaleBetween0And1.md)[Spotfire.Dxp.Application.VisualsHeatMapNormalizationStandardDeviation](T_Spotfire_Dxp_Application_Visuals_HeatMapNormalizationStandardDeviation.md)[Spotfire.Dxp.Application.VisualsHeatMapNormalizationSubtractMean](T_Spotfire_Dxp_Application_Visuals_HeatMapNormalizationSubtractMean.md)[Spotfire.Dxp.Application.VisualsHeatMapNormalizationSubtractMedian](T_Spotfire_Dxp_Application_Visuals_HeatMapNormalizationSubtractMedian.md)[Spotfire.Dxp.Application.VisualsHeatMapNormalizationTrimmedMean](T_Spotfire_Dxp_Application_Visuals_HeatMapNormalizationTrimmedMean.md)[Spotfire.Dxp.Application.VisualsHeatMapNormalizationZScoreCalculation](T_Spotfire_Dxp_Application_Visuals_HeatMapNormalizationZScoreCalculation.md)