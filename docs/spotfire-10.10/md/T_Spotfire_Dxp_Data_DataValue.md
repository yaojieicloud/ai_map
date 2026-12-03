# DataValue Class

| DataValue Class | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
An abstract base class for flyweight data value containers. More precisely, a DataValue instance contains

            a value of a particular DataType, and thus every DataValue has a corresponding DataType. (This is not

            necessarily true for the methods marked Obsolete in this class.) Instances of the generic subclass are

            normally used, often explicitly, and this non-generic base class is provided only for convenience in

            contexts where the generic type is not known, or variable. Note that this class is intended as a flyweight,

            that is, as a reusable container. This means that it is not optimized for memory and is unsuitable for

            representing arrays or matrices of data values, where a separate DataValue instance is used for each cell.

            Consider using a more compact representation of the values for such purposes. The DataValue class is not

            serializable and should not be used for persistent storage.
## Inheritance Hierarchy

---
SystemObjectSpotfire.Dxp.DataDataValue[Spotfire.Dxp.DataDataValueT](T_Spotfire_Dxp_Data_DataValue_1.md)Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public abstract class DataValue
```

The DataValue type exposes the following members.

## Properties

---

|   | Name | Description |
| --- | --- | --- |
|   | [DataType](P_Spotfire_Dxp_Data_DataValue_DataType.md) | Gets the data type corresponding to the runtime values that can be stored in this value container. The data type is fixed, since a data value cannot be used for values of varying types. |
|   | [ErrorValue](P_Spotfire_Dxp_Data_DataValue_ErrorValue.md) | Obsolete.Gets or sets the data error associated with this DataValue. |
|   | [HasValidValue](P_Spotfire_Dxp_Data_DataValue_HasValidValue.md) | Gets a value indicating whether this DataValue contains a valid value. If HasValidValue is false, then either IsNullValue is true or HasDataError is true, but not both. If HasValidValue is true, the IsNullValue and HasDataError are both false. |
|   | [Index](P_Spotfire_Dxp_Data_DataValue_Index.md) | Obsolete.Gets the row index associated with this DataValue, if applicable. |
|   | [IsError](P_Spotfire_Dxp_Data_DataValue_IsError.md) | Obsolete.Gets a value indicating whether the DataValue represents an error. |
|   | [IsNullValue](P_Spotfire_Dxp_Data_DataValue_IsNullValue.md) | Gets a value indicating whether this DataValue instance represents a null value, or, more precisely, an invalid value with a null data error. |
|   | [IsValid](P_Spotfire_Dxp_Data_DataValue_IsValid.md) | Obsolete.Gets or sets a value indicating whether the contained data value is valid. |
|   | [ValidValue](P_Spotfire_Dxp_Data_DataValue_ValidValue.md) | Gets or sets the runtime value contained in this DataValue instance, as a boxed value. The getter returns null for reference types and default(T) for value types, if the HasValidValue is false. After setting a valid value HasValidValue will be true, HasDataError and IsNullValue will be false, and DataError will return null. |
|   | [Value](P_Spotfire_Dxp_Data_DataValue_Value.md) | Obsolete.Gets the value contained in this DataValue instance. |
Top
## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | [AssignFrom](M_Spotfire_Dxp_Data_DataValue_AssignFrom.md) | Sets this DataValue instance equal to another DataValue instance. |
|   | [Clone](M_Spotfire_Dxp_Data_DataValue_Clone.md) | Creates a copy of this instance. |
|   | [Create(DataType)](M_Spotfire_Dxp_Data_DataValue_Create.md) | Creates a DataValue instance of a given data type. |
|   | [Create(DataType, Object)](M_Spotfire_Dxp_Data_DataValue_Create_1.md) | Creates a DataValue instance of a given data type and with a provided initial value. |
|   | [CreateT](M_Spotfire_Dxp_Data_DataValue_Create__1.md) | Creates a DataValue instance of a given runtime type. |
|   | [CreateT(T)](M_Spotfire_Dxp_Data_DataValue_Create__1_1.md) | Creates a DataValue instance of a given runtime type and with a provided initial value. |
|   | [CreateT(T, Boolean)](M_Spotfire_Dxp_Data_DataValue_Create__1_2.md) | Creates a DataValue instance of a given runtime type and with a provided initial value. This method is redundant but useful in practice. |
|   | Equals | Determines whether the specified Object is equal to the current Object.(Inherited fromObject.) |
|   | Finalize | Allows an object to try to free resources and perform other cleanup operations before it is reclaimed by garbage collection.(Inherited fromObject.) |
|   | GetHashCode | Serves as a hash function for a particular type.(Inherited fromObject.) |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | MemberwiseClone | Creates a shallow copy of the current Object.(Inherited fromObject.) |
|   | [SetNullValue](M_Spotfire_Dxp_Data_DataValue_SetNullValue.md) | Makes this DataValue instance represent a null value. That is, an invalid value with a null data error. After the method call, HasValidValue will return false, IsNullValue will return true, and HasDataError will return false. The ValidValue property will be null or default(T). |
|   | ToString | Returns a string that represents the current object.(Inherited fromObject.) |
Top
## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)