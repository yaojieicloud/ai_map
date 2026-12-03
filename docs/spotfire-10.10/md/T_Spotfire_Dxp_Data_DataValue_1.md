# DataValueT Class

| DataValueT Class | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Generic flyweight data value container.
## Inheritance Hierarchy

---
SystemObject[Spotfire.Dxp.DataDataValue](T_Spotfire_Dxp_Data_DataValue.md)Spotfire.Dxp.DataDataValueTNamespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public sealed class DataValue<T> : DataValue, IDataValueProducer
```

##### Type Parameters
TThe runtime type of the value.
The DataValueT type exposes the following members.

## Constructors

---

|   | Name | Description |
| --- | --- | --- |
|   | [DataValueT](M_Spotfire_Dxp_Data_DataValue_1__ctor.md) | Obsolete.Initializes a new instance of the DataValueT class. Default constructor, which creates a null value. |
|   | [DataValueT(T)](M_Spotfire_Dxp_Data_DataValue_1__ctor_1.md) | Obsolete.Initializes a new instance of the DataValueT class. Creates a new instance with a valid value. |
|   | [DataValueT(T, Int32)](M_Spotfire_Dxp_Data_DataValue_1__ctor_2.md) | Obsolete.Initializes a new instance of the DataValueT class. Creates a new instance with a valid value. |
|   | [DataValueT(T, Int32, Boolean)](M_Spotfire_Dxp_Data_DataValue_1__ctor_3.md) | Obsolete.Initializes a new instance of the DataValueT class. Creates a new, possibly invalid instance. |
Top
## Properties

---

|   | Name | Description |
| --- | --- | --- |
|   | [DataType](P_Spotfire_Dxp_Data_DataValue_1_DataType.md) | Gets the data type corresponding to the runtime values that can be stored in this value container. The data type is fixed, since a data value cannot be used for values of varying types.(Overrides[DataValueDataType](P_Spotfire_Dxp_Data_DataValue_DataType.md).) |
|   | [ErrorValue](P_Spotfire_Dxp_Data_DataValue_1_ErrorValue.md) | Obsolete.Gets or sets the error associated with the contained value.(Overrides[DataValueErrorValue](P_Spotfire_Dxp_Data_DataValue_ErrorValue.md).) |
|   | [HasValidValue](P_Spotfire_Dxp_Data_DataValue_1_HasValidValue.md) | Gets a value indicating whether this DataValue contains a valid value. If HasValidValue is false, then either IsNullValue is true or HasDataError is true, but not both. If HasValidValue is true, the IsNullValue and HasDataError are both false.(Overrides[DataValueHasValidValue](P_Spotfire_Dxp_Data_DataValue_HasValidValue.md).) |
|   | [Index](P_Spotfire_Dxp_Data_DataValue_1_Index.md) | Obsolete.Gets the row index, if applicable.(Overrides[DataValueIndex](P_Spotfire_Dxp_Data_DataValue_Index.md).) |
|   | [IsError](P_Spotfire_Dxp_Data_DataValue_1_IsError.md) | Obsolete.Gets a value indicating whether this instance represents an error, such as a numeric overflow in a calculation.(Overrides[DataValueIsError](P_Spotfire_Dxp_Data_DataValue_IsError.md).) |
|   | [IsNullValue](P_Spotfire_Dxp_Data_DataValue_1_IsNullValue.md) | Gets a value indicating whether this DataValue instance represents a null value, or, more precisely, an invalid value with a null data error.(Overrides[DataValueIsNullValue](P_Spotfire_Dxp_Data_DataValue_IsNullValue.md).) |
|   | [IsValid](P_Spotfire_Dxp_Data_DataValue_1_IsValid.md) | Obsolete.Gets or sets a value indicating whether there is a valid value.(Overrides[DataValueIsValid](P_Spotfire_Dxp_Data_DataValue_IsValid.md).) |
|   | [ValidValue](P_Spotfire_Dxp_Data_DataValue_1_ValidValue.md) | Gets or sets the valid value contained in this DataValue instance. A default value is returned if there is no valid value. After setting a valid value HasValidValue will be true, HasDataError and IsNullValue will be false, and DataError will return null. |
|   | [Value](P_Spotfire_Dxp_Data_DataValue_1_Value.md) | Obsolete.Gets or sets the contained value. Note that unboxed values are used, unlike the property with the same name in the base class. |
Top
## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | [AssignFrom](M_Spotfire_Dxp_Data_DataValue_1_AssignFrom.md) | Sets this DataValue instance equal to another DataValue instance.(Overrides[DataValueAssignFrom(DataValue)](M_Spotfire_Dxp_Data_DataValue_AssignFrom.md).) |
|   | [Clone](M_Spotfire_Dxp_Data_DataValue_1_Clone.md) | Creates a copy of this instance.(Overrides[DataValueClone](M_Spotfire_Dxp_Data_DataValue_Clone.md).) |
|   | [Equals](M_Spotfire_Dxp_Data_DataValue_1_Equals.md) | Compares two DataValue instances for equality, using the System.Object implementation.(OverridesObjectEquals(Object).) |
|   | [GetHashCode](M_Spotfire_Dxp_Data_DataValue_1_GetHashCode.md) | Gets a hash code for this instance, using the System.Object implementation.(OverridesObjectGetHashCode.) |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | [Next](M_Spotfire_Dxp_Data_DataValue_1_Next.md) | Obsolete.The class can be used as a flyweight IDataValueProducer, in which case a single instance is reused. |
|   | [SetNullValue](M_Spotfire_Dxp_Data_DataValue_1_SetNullValue.md) | Makes this DataValue instance represents a null value. That is, an invalid value with a null data error. After the method call, HasValidValue will return false, IsNullValue will return true, and HasDataError will return false. The ValidValue property will be null.(Overrides[DataValueSetNullValue](M_Spotfire_Dxp_Data_DataValue_SetNullValue.md).) |
|   | [ToString](M_Spotfire_Dxp_Data_DataValue_1_ToString.md) | Gets a string representation of this DataValue instance, intended for human readers and debugging purposes.(OverridesObjectToString.) |
Top
## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)