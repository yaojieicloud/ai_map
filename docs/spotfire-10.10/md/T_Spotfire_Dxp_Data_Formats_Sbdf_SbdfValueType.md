# SbdfValueType Class

| SbdfValueType Class | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Represents the type of a data value or metadata property in Sbdf.
## Inheritance Hierarchy

---
SystemObjectSpotfire.Dxp.Data.Formats.SbdfSbdfValueTypeNamespace:[Spotfire.Dxp.Data.Formats.Sbdf](N_Spotfire_Dxp_Data_Formats_Sbdf.md)Assembly:Spotfire.Dxp.Data.Formats.Sbdf (in Spotfire.Dxp.Data.Formats.Sbdf.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public sealed class SbdfValueType
```

The SbdfValueType type exposes the following members.

## Properties

---

|   | Name | Description |
| --- | --- | --- |
|   | [DefaultValue](P_Spotfire_Dxp_Data_Formats_Sbdf_SbdfValueType_DefaultValue.md) | Gets the default value for this type. |
|   | [InvalidValue](P_Spotfire_Dxp_Data_Formats_Sbdf_SbdfValueType_InvalidValue.md) | Gets an object representing an invalid value. |
|   | [IsArrayType](P_Spotfire_Dxp_Data_Formats_Sbdf_SbdfValueType_IsArrayType.md) | Gets a value indicating whether this is an array type. |
|   | [IsSimpleType](P_Spotfire_Dxp_Data_Formats_Sbdf_SbdfValueType_IsSimpleType.md) | Gets a value indicating whether this is a simple value type. |
|   | [TypeId](P_Spotfire_Dxp_Data_Formats_Sbdf_SbdfValueType_TypeId.md) | Gets the type identifier of this value type. |
Top
## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | [ConvertValue](M_Spotfire_Dxp_Data_Formats_Sbdf_SbdfValueType_ConvertValue.md) | Potentially convert the value specified into this type. |
|   | [ConvertValueTypeToBinary](M_Spotfire_Dxp_Data_Formats_Sbdf_SbdfValueType_ConvertValueTypeToBinary.md) | Converts a SbdfValueType instance to a byte array. |
|   | [Equals](M_Spotfire_Dxp_Data_Formats_Sbdf_SbdfValueType_Equals.md) | Determines if two SbdfValueType objects are equal.(OverridesObjectEquals(Object).) |
|   | [ErrorValue](M_Spotfire_Dxp_Data_Formats_Sbdf_SbdfValueType_ErrorValue.md) | Returns an object representing an error value. |
|   | [FromBinary](M_Spotfire_Dxp_Data_Formats_Sbdf_SbdfValueType_FromBinary.md) | Converts a byte array to a SbdfValueType instance. |
|   | [FromRuntimeType](M_Spotfire_Dxp_Data_Formats_Sbdf_SbdfValueType_FromRuntimeType.md) | Constructs a SbdfValueType from a Type. |
|   | [GetErrorString](M_Spotfire_Dxp_Data_Formats_Sbdf_SbdfValueType_GetErrorString.md) | Gets the error string from the error value held in value. |
|   | [GetHashCode](M_Spotfire_Dxp_Data_Formats_Sbdf_SbdfValueType_GetHashCode.md) | Calculates the hash code of this instance.(OverridesObjectGetHashCode.) |
|   | [GetReplacedValue](M_Spotfire_Dxp_Data_Formats_Sbdf_SbdfValueType_GetReplacedValue.md) | Gets the inner replaced value held in value. |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | [GetValueTypeFromId](M_Spotfire_Dxp_Data_Formats_Sbdf_SbdfValueType_GetValueTypeFromId.md) | Gets a value type instance for a given type identifier. |
|   | [IsArrayTypeId](M_Spotfire_Dxp_Data_Formats_Sbdf_SbdfValueType_IsArrayTypeId.md) | Gets a value indicating whether a given type identifier corresponds to an array type. |
|   | [IsErrorValue](M_Spotfire_Dxp_Data_Formats_Sbdf_SbdfValueType_IsErrorValue.md) | Determines if value is an error value. |
|   | [IsInvalidValue](M_Spotfire_Dxp_Data_Formats_Sbdf_SbdfValueType_IsInvalidValue.md) | Determines if value is an invalid value. |
|   | [IsReplacedValue](M_Spotfire_Dxp_Data_Formats_Sbdf_SbdfValueType_IsReplacedValue.md) | Determines if value is a replaced value. |
|   | [IsSimpleTypeId](M_Spotfire_Dxp_Data_Formats_Sbdf_SbdfValueType_IsSimpleTypeId.md) | Gets a value indicating whether a given type identifier corresponds to a simple type. |
|   | [Read](M_Spotfire_Dxp_Data_Formats_Sbdf_SbdfValueType_Read.md) | Reads a SbdfValueType from the binary reader. |
|   | [ReplacedValue](M_Spotfire_Dxp_Data_Formats_Sbdf_SbdfValueType_ReplacedValue.md) | Returns an object representing a replaced null value. |
|   | [ToString](M_Spotfire_Dxp_Data_Formats_Sbdf_SbdfValueType_ToString.md) | Returns a string representation of this instance.(OverridesObjectToString.) |
|   | [Write](M_Spotfire_Dxp_Data_Formats_Sbdf_SbdfValueType_Write.md) | Writes the contents of this instance to writer. |
Top
## Fields

---

|   | Name | Description |
| --- | --- | --- |
|   | [Binary](F_Spotfire_Dxp_Data_Formats_Sbdf_SbdfValueType_Binary.md) | The Binary value type. |
|   | [Bool](F_Spotfire_Dxp_Data_Formats_Sbdf_SbdfValueType_Bool.md) | The Boolean value type. |
|   | [Date](F_Spotfire_Dxp_Data_Formats_Sbdf_SbdfValueType_Date.md) | The Date value type. |
|   | [DateTime](F_Spotfire_Dxp_Data_Formats_Sbdf_SbdfValueType_DateTime.md) | The DateTime value type. |
|   | [Decimal](F_Spotfire_Dxp_Data_Formats_Sbdf_SbdfValueType_Decimal.md) | The Binary value type. |
|   | [Double](F_Spotfire_Dxp_Data_Formats_Sbdf_SbdfValueType_Double.md) | The Double value type. |
|   | [Float](F_Spotfire_Dxp_Data_Formats_Sbdf_SbdfValueType_Float.md) | The Float value type. |
|   | [Int](F_Spotfire_Dxp_Data_Formats_Sbdf_SbdfValueType_Int.md) | The Integer value type. |
|   | [Long](F_Spotfire_Dxp_Data_Formats_Sbdf_SbdfValueType_Long.md) | The Long integer value type. |
|   | [String](F_Spotfire_Dxp_Data_Formats_Sbdf_SbdfValueType_String.md) | The String value type. |
|   | [Time](F_Spotfire_Dxp_Data_Formats_Sbdf_SbdfValueType_Time.md) | The Time value type. |
|   | [TimeSpan](F_Spotfire_Dxp_Data_Formats_Sbdf_SbdfValueType_TimeSpan.md) | The TimeSpan value type. |
Top
## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[Spotfire.Dxp.Data.Formats.Sbdf Namespace](N_Spotfire_Dxp_Data_Formats_Sbdf.md)