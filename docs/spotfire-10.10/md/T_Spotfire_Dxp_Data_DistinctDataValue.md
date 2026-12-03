# DistinctDataValue Class

| DistinctDataValue Class | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
A wrapper class that holds a value that can occur in the column of a data table. 

            The class provides equality and an ordering of the values even if they are of different underlying types.

            Values of the class can therefore be used in UndoableList and UndoableDictionary.
## Inheritance Hierarchy

---
SystemObjectSpotfire.Dxp.DataDistinctDataValueNamespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
[SerializableAttribute] [PersistenceVersionAttribute(2, 0)] [ImmutableAttribute] public sealed class DistinctDataValue : IComparable<DistinctDataValue>
```

The DistinctDataValue type exposes the following members.

## Constructors

---

|   | Name | Description |
| --- | --- | --- |
|   | [DistinctDataValue](M_Spotfire_Dxp_Data_DistinctDataValue__ctor.md) | Initializes a new instance of the DistinctDataValue class. The value must be of a type that can be stored in the column of a data table. |
Top
## Properties

---

|   | Name | Description |
| --- | --- | --- |
|   | [Value](P_Spotfire_Dxp_Data_DistinctDataValue_Value.md) | Gets the value. |
Top
## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | [CompareTo](M_Spotfire_Dxp_Data_DistinctDataValue_CompareTo.md) | Compares the current object to another DistinctDataValue. |
|   | [Equals](M_Spotfire_Dxp_Data_DistinctDataValue_Equals.md) | Determines whether the specified Object is equal to this instance.(OverridesObjectEquals(Object).) |
|   | [GetHashCode](M_Spotfire_Dxp_Data_DistinctDataValue_GetHashCode.md) | Returns a hash code for this instance.(OverridesObjectGetHashCode.) |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | ToString | Returns a string that represents the current object.(Inherited fromObject.) |
Top
## Remarks

---
If the underlying types differ the values are never considered equal.
## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)