# HeatMapEmptyValueReplacement Class

| HeatMapEmptyValueReplacement Class | Spotfire 15.1 API Reference |
| --- | --- |
Base class for[HeatMap](T_Spotfire_Dxp_Application_Visuals_HeatMap.md)empty value replacements.
## Inheritance Hierarchy

---
SystemObjectSpotfire.Dxp.Application.VisualsHeatMapEmptyValueReplacement[Spotfire.Dxp.Application.VisualsHeatMapEmptyValueReplacementColumnAverage](T_Spotfire_Dxp_Application_Visuals_HeatMapEmptyValueReplacementColumnAverage.md)[Spotfire.Dxp.Application.VisualsHeatMapEmptyValueReplacementConstant](T_Spotfire_Dxp_Application_Visuals_HeatMapEmptyValueReplacementConstant.md)[Spotfire.Dxp.Application.VisualsHeatMapEmptyValueReplacementRowAverage](T_Spotfire_Dxp_Application_Visuals_HeatMapEmptyValueReplacementRowAverage.md)[Spotfire.Dxp.Application.VisualsHeatMapEmptyValueReplacementRowInterpolation](T_Spotfire_Dxp_Application_Visuals_HeatMapEmptyValueReplacementRowInterpolation.md)Namespace:[Spotfire.Dxp.Application.Visuals](N_Spotfire_Dxp_Application_Visuals.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
[SerializableAttribute] [PersistenceVersionAttribute(6, 0)] public abstract class HeatMapEmptyValueReplacement : ISerializable
```

The HeatMapEmptyValueReplacement type exposes the following members.

## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | [CreateColumnAverageEmptyValueReplacement](M_Spotfire_Dxp_Application_Visuals_HeatMapEmptyValueReplacement_CreateColumnAverageEmptyValueReplacement.md) | Creates a column average empty value replacement. |
|   | [CreateConstantEmptyValueReplacement](M_Spotfire_Dxp_Application_Visuals_HeatMapEmptyValueReplacement_CreateConstantEmptyValueReplacement.md) | Creates a constant empty value replacement. |
|   | [CreateRowAverageEmptyValueReplacement](M_Spotfire_Dxp_Application_Visuals_HeatMapEmptyValueReplacement_CreateRowAverageEmptyValueReplacement.md) | Creates a row average empty value replacement. |
|   | [CreateRowInterpolationEmptyValueReplacement](M_Spotfire_Dxp_Application_Visuals_HeatMapEmptyValueReplacement_CreateRowInterpolationEmptyValueReplacement.md) | Creates a row interpolation empty value replacement. |
|   | Equals | Determines whether the specified object is equal to the current object.(Inherited fromObject.) |
|   | Finalize | Allows an object to try to free resources and perform other cleanup operations before it is reclaimed by garbage collection.(Inherited fromObject.) |
|   | GetHashCode | Serves as the default hash function.(Inherited fromObject.) |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | MemberwiseClone | Creates a shallow copy of the current Object.(Inherited fromObject.) |
|   | ToString | Returns a string that represents the current object.(Inherited fromObject.) |
Top
## Explicit Interface Implementations

---

|   | Name | Description |
| --- | --- | --- |
|   | [ISerializableGetObjectData](M_Spotfire_Dxp_Application_Visuals_HeatMapEmptyValueReplacement_System_Runtime_Serialization_ISerializable_GetObjectData.md) | Populates a SerializationInfo with the data needed to serialize the target object. |
Top
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[Spotfire.Dxp.Application.Visuals Namespace](N_Spotfire_Dxp_Application_Visuals.md)