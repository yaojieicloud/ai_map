# Range Structure

| Range Structure | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
ARangerepresents a double-precision floating-point interval.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
[SerializableAttribute] [PersistenceVersionAttribute(2, 0)] public struct Range
```

The Range type exposes the following members.

## Constructors

---

|   | Name | Description |
| --- | --- | --- |
|   | [Range(Range)](M_Spotfire_Dxp_Data_Range__ctor.md) | Initializes a new instance of the Range struct. Copy constructor. |
|   | [Range(Double, Double)](M_Spotfire_Dxp_Data_Range__ctor_1.md) | Initializes a new instance of the Range struct. |
Top
## Properties

---

|   | Name | Description |
| --- | --- | --- |
|   | [High](P_Spotfire_Dxp_Data_Range_High.md) | Gets the high limit of the range. |
|   | [IsEmptyRange](P_Spotfire_Dxp_Data_Range_IsEmptyRange.md) | Gets a value indicating whether the range is empty or not.True Returns true if the range is an empty (point) interval. |
|   | [IsUnitRange](P_Spotfire_Dxp_Data_Range_IsUnitRange.md) | Gets a value indicating whether the range is a unit range. Returns true if the range is a unit range [0, 1]. |
|   | [IsValidRange](P_Spotfire_Dxp_Data_Range_IsValidRange.md) | Gets a value indicating whether the range is valid or not. |
|   | [Low](P_Spotfire_Dxp_Data_Range_Low.md) | Gets the low limit of the range. |
|   | [Midpoint](P_Spotfire_Dxp_Data_Range_Midpoint.md) | Gets the mid-point of the range. Equal to (Low + High)/2. |
|   | [Width](P_Spotfire_Dxp_Data_Range_Width.md) | Gets the width of the range. Equal to High - Low. |
Top
## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | [Clamp](M_Spotfire_Dxp_Data_Range_Clamp.md) | Clamps the specified value to this range. That is, the returned value will be within this range. |
|   | [Contains](M_Spotfire_Dxp_Data_Range_Contains.md) | Determines whether the specified value is within the range. |
|   | [Equals](M_Spotfire_Dxp_Data_Range_Equals.md) | Compare for equality.(OverridesValueTypeEquals(Object).) |
|   | [GetHashCode](M_Spotfire_Dxp_Data_Range_GetHashCode.md) | Calculates hash code for a range.(OverridesValueTypeGetHashCode.) |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | [ToString](M_Spotfire_Dxp_Data_Range_ToString.md) | Returns a string representation of the range.(OverridesValueTypeToString.) |
Top
## Operators

---

|   | Name | Description |
| --- | --- | --- |
|   | [Equality](M_Spotfire_Dxp_Data_Range_op_Equality.md) | Compare for equality. |
|   | [Inequality](M_Spotfire_Dxp_Data_Range_op_Inequality.md) | Compare for Inequality. |
Top
## Fields

---

|   | Name | Description |
| --- | --- | --- |
|   | [EmptyRange](F_Spotfire_Dxp_Data_Range_EmptyRange.md) | Empty range. Both Low and High are 0. |
|   | [InvalidRange](F_Spotfire_Dxp_Data_Range_InvalidRange.md) | Invalid range. No operations except IsInvalid are allowed. |
|   | [UnitRange](F_Spotfire_Dxp_Data_Range_UnitRange.md) | Unit range. Low is 0 and High is 1. |
Top
## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)