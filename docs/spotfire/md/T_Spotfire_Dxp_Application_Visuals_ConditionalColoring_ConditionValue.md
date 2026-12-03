# ConditionValue Structure

| ConditionValue Structure | Spotfire 15.1 API Reference |
| --- | --- |
ConditionValue is used to specify values used in conditional coloring.Namespace:[Spotfire.Dxp.Application.Visuals.ConditionalColoring](N_Spotfire_Dxp_Application_Visuals_ConditionalColoring.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
[SerializableAttribute] [PersistenceVersionAttribute(6, 0)] [ImmutableAttribute] public struct ConditionValue : ISerializable
```

The ConditionValue type exposes the following members.

## Properties

---

|   | Name | Description |
| --- | --- | --- |
|   | [Type](P_Spotfire_Dxp_Application_Visuals_ConditionalColoring_ConditionValue_Type.md) | Gets the type of this ConditionValue. |
|   | [Value](P_Spotfire_Dxp_Application_Visuals_ConditionalColoring_ConditionValue_Value.md) | Gets the value of this ConditionValue. |
Top
## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | [CreateExpression](M_Spotfire_Dxp_Application_Visuals_ConditionalColoring_ConditionValue_CreateExpression.md) | Creates a ConditionValue containing the specified expression. |
|   | [CreateLiteral(Object)](M_Spotfire_Dxp_Application_Visuals_ConditionalColoring_ConditionValue_CreateLiteral.md) | Creates a ConditionValue containing the specified literal. |
|   | [CreateLiteral(Object, DataType)](M_Spotfire_Dxp_Application_Visuals_ConditionalColoring_ConditionValue_CreateLiteral_1.md) | Creates a ConditionValue containing the specified literal. |
|   | [CreatePercentileValue](M_Spotfire_Dxp_Application_Visuals_ConditionalColoring_ConditionValue_CreatePercentileValue.md) | Creates a ConditionValue containing the specified percentile value. |
|   | [CreatePercentValue](M_Spotfire_Dxp_Application_Visuals_ConditionalColoring_ConditionValue_CreatePercentValue.md) | Creates a ConditionValue containing the specified percent value. |
|   | [Equals](M_Spotfire_Dxp_Application_Visuals_ConditionalColoring_ConditionValue_Equals.md) | Indicates whether this instance and a specified object are equal.(OverridesValueTypeEquals(Object).) |
|   | [GetHashCode](M_Spotfire_Dxp_Application_Visuals_ConditionalColoring_ConditionValue_GetHashCode.md) | Returns the hash code for this instance.(OverridesValueTypeGetHashCode.) |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | ToString | Returns the fully qualified type name of this instance.(Inherited fromValueType.) |
Top
## Operators

---

|   | Name | Description |
| --- | --- | --- |
|   | [Equality](M_Spotfire_Dxp_Application_Visuals_ConditionalColoring_ConditionValue_op_Equality.md) | Implements the operator ==. Compares two ConditionValues for equality. |
|   | [Inequality](M_Spotfire_Dxp_Application_Visuals_ConditionalColoring_ConditionValue_op_Inequality.md) | Implements the operator !=. Compares two ConditionValues for inequality. |
Top
## Fields

---

|   | Name | Description |
| --- | --- | --- |
|   | [AverageValue](F_Spotfire_Dxp_Application_Visuals_ConditionalColoring_ConditionValue_AverageValue.md) | A ConditionValue of type AverageValue. |
|   | [Empty](F_Spotfire_Dxp_Application_Visuals_ConditionalColoring_ConditionValue_Empty.md) | A empty ConditionValue. |
|   | [MaxValue](F_Spotfire_Dxp_Application_Visuals_ConditionalColoring_ConditionValue_MaxValue.md) | A ConditionValue of type MaxValue. |
|   | [MedianValue](F_Spotfire_Dxp_Application_Visuals_ConditionalColoring_ConditionValue_MedianValue.md) | A ConditionValue of type MedianValue. |
|   | [MinValue](F_Spotfire_Dxp_Application_Visuals_ConditionalColoring_ConditionValue_MinValue.md) | A ConditionValue of type MinValue. |
Top
## Explicit Interface Implementations

---

|   | Name | Description |
| --- | --- | --- |
|   | [ISerializableGetObjectData](M_Spotfire_Dxp_Application_Visuals_ConditionalColoring_ConditionValue_System_Runtime_Serialization_ISerializable_GetObjectData.md) | Populates a SerializationInfo with the data needed to serialize the target object. |
Top
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[Spotfire.Dxp.Application.Visuals.ConditionalColoring Namespace](N_Spotfire_Dxp_Application_Visuals_ConditionalColoring.md)