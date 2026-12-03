# StdfValueType Class

| StdfValueType Class | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Represents the type of a data value or metadata property in STDF.
## Inheritance Hierarchy

---
SystemObjectSpotfire.Dxp.Data.Formats.StdfStdfValueTypeNamespace:[Spotfire.Dxp.Data.Formats.Stdf](N_Spotfire_Dxp_Data_Formats_Stdf.md)Assembly:Spotfire.Dxp.Data.Formats.Stdf (in Spotfire.Dxp.Data.Formats.Stdf.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public sealed class StdfValueType
```

The StdfValueType type exposes the following members.

## Properties

---

|   | Name | Description |
| --- | --- | --- |
|   | [DefaultValue](P_Spotfire_Dxp_Data_Formats_Stdf_StdfValueType_DefaultValue.md) | Gets the default value for this type. |
|   | [IsArrayType](P_Spotfire_Dxp_Data_Formats_Stdf_StdfValueType_IsArrayType.md) | Gets a value indicating whether this is an array type. |
|   | [IsSimpleType](P_Spotfire_Dxp_Data_Formats_Stdf_StdfValueType_IsSimpleType.md) | Gets a value indicating whether this is a simple value type. |
|   | [IsSupportedInStdfVersionOne](P_Spotfire_Dxp_Data_Formats_Stdf_StdfValueType_IsSupportedInStdfVersionOne.md) | Gets a value indicating whether this value type was supported in STDF 1.0. |
|   | [NullValue](P_Spotfire_Dxp_Data_Formats_Stdf_StdfValueType_NullValue.md) | Gets an object representing a null value. |
|   | [RuntimeType](P_Spotfire_Dxp_Data_Formats_Stdf_StdfValueType_RuntimeType.md) | Gets the runtime type corresponding to this StdfValueType instance. |
|   | [TypeId](P_Spotfire_Dxp_Data_Formats_Stdf_StdfValueType_TypeId.md) | Gets the type identifier of this value type. |
|   | [TypeName](P_Spotfire_Dxp_Data_Formats_Stdf_StdfValueType_TypeName.md) | Gets the name of this value type in the latest version of the format. |
|   | [TypeNameInStdfVersionOne](P_Spotfire_Dxp_Data_Formats_Stdf_StdfValueType_TypeNameInStdfVersionOne.md) | Gets the name of this value type used in version 1.0 of the format. |
Top
## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | [Equals](M_Spotfire_Dxp_Data_Formats_Stdf_StdfValueType_Equals.md) | Determines if two ValueType objects are equal.(OverridesObjectEquals(Object).) |
|   | [ErrorValue](M_Spotfire_Dxp_Data_Formats_Stdf_StdfValueType_ErrorValue.md) | Returns an object representing an error value. |
|   | [FormatValue](M_Spotfire_Dxp_Data_Formats_Stdf_StdfValueType_FormatValue.md) | Returns the STDF string encoding of a given value. |
|   | [FromRuntimeType](M_Spotfire_Dxp_Data_Formats_Stdf_StdfValueType_FromRuntimeType.md) | Constructs a StdfValueType from a Type. |
|   | [GetErrorString](M_Spotfire_Dxp_Data_Formats_Stdf_StdfValueType_GetErrorString.md) | Gets the error string from the error value held in value. |
|   | [GetHashCode](M_Spotfire_Dxp_Data_Formats_Stdf_StdfValueType_GetHashCode.md) | Calculates the hash code of this instance.(OverridesObjectGetHashCode.) |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | [GetValueType](M_Spotfire_Dxp_Data_Formats_Stdf_StdfValueType_GetValueType.md) | Gets a StdfValueType from a string representation. |
|   | [GetValueTypeFromId](M_Spotfire_Dxp_Data_Formats_Stdf_StdfValueType_GetValueTypeFromId.md) | Gets a value type instance for a given type identifier. |
|   | [IsArrayTypeId](M_Spotfire_Dxp_Data_Formats_Stdf_StdfValueType_IsArrayTypeId.md) | Gets a value indicating whether a given type identifier corresponds to an array type. |
|   | [IsErrorValue](M_Spotfire_Dxp_Data_Formats_Stdf_StdfValueType_IsErrorValue.md) | Determines if value is an error value. |
|   | [IsInvalidValue](M_Spotfire_Dxp_Data_Formats_Stdf_StdfValueType_IsInvalidValue.md) | Determines if value is an invalid value (null or error). |
|   | [IsNullValue](M_Spotfire_Dxp_Data_Formats_Stdf_StdfValueType_IsNullValue.md) | Determines if value is an null/missing value. |
|   | [IsSimpleTypeId](M_Spotfire_Dxp_Data_Formats_Stdf_StdfValueType_IsSimpleTypeId.md) | Gets a value indicating whether a given type identifier corresponds to a simple type. |
|   | [ToString](M_Spotfire_Dxp_Data_Formats_Stdf_StdfValueType_ToString.md) | Returns a string representation of this instance intended for human readers.(OverridesObjectToString.) |
|   | [TryParseValue](M_Spotfire_Dxp_Data_Formats_Stdf_StdfValueType_TryParseValue.md) | Tries to create a value of this type from a text string. |
Top
## Fields

---

|   | Name | Description |
| --- | --- | --- |
|   | [Binary](F_Spotfire_Dxp_Data_Formats_Stdf_StdfValueType_Binary.md) | The Binary value type. |
|   | [Bool](F_Spotfire_Dxp_Data_Formats_Stdf_StdfValueType_Bool.md) | The Boolean value type. |
|   | [Date](F_Spotfire_Dxp_Data_Formats_Stdf_StdfValueType_Date.md) | The Date value type. |
|   | [DateTime](F_Spotfire_Dxp_Data_Formats_Stdf_StdfValueType_DateTime.md) | The DateTime value type. |
|   | [Decimal](F_Spotfire_Dxp_Data_Formats_Stdf_StdfValueType_Decimal.md) | The Decimal value type. |
|   | [Double](F_Spotfire_Dxp_Data_Formats_Stdf_StdfValueType_Double.md) | The Double value type. |
|   | [Float](F_Spotfire_Dxp_Data_Formats_Stdf_StdfValueType_Float.md) | The Float value type. |
|   | [Int](F_Spotfire_Dxp_Data_Formats_Stdf_StdfValueType_Int.md) | The Integer value type. |
|   | [Long](F_Spotfire_Dxp_Data_Formats_Stdf_StdfValueType_Long.md) | The Long integer value type. |
|   | [String](F_Spotfire_Dxp_Data_Formats_Stdf_StdfValueType_String.md) | The String value type. |
|   | [Time](F_Spotfire_Dxp_Data_Formats_Stdf_StdfValueType_Time.md) | The Time value type. |
|   | [TimeSpan](F_Spotfire_Dxp_Data_Formats_Stdf_StdfValueType_TimeSpan.md) | The TimeSpan value type. |
Top
## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[Spotfire.Dxp.Data.Formats.Stdf Namespace](N_Spotfire_Dxp_Data_Formats_Stdf.md)