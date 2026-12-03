# DistinctDataValue Class

| DistinctDataValue Class | Spotfire 15.1 API Reference |
| --- | --- |
A wrapper class that holds a value that can occur in the column of a data table. 

            The class provides equality and an ordering of the values even if they are of different underlying types.

            Values of the class can therefore be used in UndoableList and UndoableDictionary.
## Inheritance Hierarchy

---
SystemObjectSpotfire.Dxp.DataDistinctDataValueNamespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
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
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)