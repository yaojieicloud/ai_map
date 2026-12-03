# ValueRange Structure

| ValueRange Structure | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
AValueRangerepresents an interval in a scale containing values

            of arbitrary types. The range is defined by the properties[High](P_Spotfire_Dxp_Application_Filters_ValueRange_High.md)and[Low](P_Spotfire_Dxp_Application_Filters_ValueRange_Low.md).Namespace:[Spotfire.Dxp.Application.Filters](N_Spotfire_Dxp_Application_Filters.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
[SerializableAttribute] [PersistenceVersionAttribute(2, 0)] public struct ValueRange : ISerializable
```

The ValueRange type exposes the following members.

## Constructors

---

|   | Name | Description |
| --- | --- | --- |
|   | [ValueRange(ValueRange)](M_Spotfire_Dxp_Application_Filters_ValueRange__ctor.md) | Initializes a new instance of type ValueRange given a range to copy. |
|   | [ValueRange(Object, Object)](M_Spotfire_Dxp_Application_Filters_ValueRange__ctor_1.md) | Initializes a new instance of type ValueRange. |
Top
## Properties

---

|   | Name | Description |
| --- | --- | --- |
|   | [High](P_Spotfire_Dxp_Application_Filters_ValueRange_High.md) | Gets the high limit of the range. |
|   | [IsFullRange](P_Spotfire_Dxp_Application_Filters_ValueRange_IsFullRange.md) | Gets a value indicating whether or not this range is full, having both the low and high properties set to their respective [t:Endpoint] values. |
|   | [IsValidRange](P_Spotfire_Dxp_Application_Filters_ValueRange_IsValidRange.md) | Gets a value indicating whether or not this range is valid. |
|   | [Low](P_Spotfire_Dxp_Application_Filters_ValueRange_Low.md) | Gets the low limit of the range. |
Top
## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | [Equals](M_Spotfire_Dxp_Application_Filters_ValueRange_Equals.md) | Indicates whether this instance and a specified object are equal.(OverridesValueTypeEquals(Object).) |
|   | [GetHashCode](M_Spotfire_Dxp_Application_Filters_ValueRange_GetHashCode.md) | Returns the hash code for this instance.(OverridesValueTypeGetHashCode.) |
|   | [GetObjectData](M_Spotfire_Dxp_Application_Filters_ValueRange_GetObjectData.md) | Implements ISerializable. |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | [ToString](M_Spotfire_Dxp_Application_Filters_ValueRange_ToString.md) | Returns the fully qualified type name of this instance.(OverridesValueTypeToString.) |
Top
## Operators

---

|   | Name | Description |
| --- | --- | --- |
|   | [Equality](M_Spotfire_Dxp_Application_Filters_ValueRange_op_Equality.md) | Tests two object of type ValueRange for equality. |
|   | [Inequality](M_Spotfire_Dxp_Application_Filters_ValueRange_op_Inequality.md) | Tests two object of type ValueRange for inequality. |
Top
## Remarks

---
Do not use the empty constructor of this struct to create new

            instances. Doing so will cause the range to be invalid.
## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[Spotfire.Dxp.Application.Filters Namespace](N_Spotfire_Dxp_Application_Filters.md)