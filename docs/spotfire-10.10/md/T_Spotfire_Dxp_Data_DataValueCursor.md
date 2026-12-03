# DataValueCursor Class

| DataValueCursor Class | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Non-generic cursor class for efficient enumeration of data values.
## Inheritance Hierarchy

---
SystemObjectSpotfire.Dxp.DataDataValueCursor[Spotfire.Dxp.DataDataValueCursorT](T_Spotfire_Dxp_Data_DataValueCursor_1.md)Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public abstract class DataValueCursor
```

The DataValueCursor type exposes the following members.

## Properties

---

|   | Name | Description |
| --- | --- | --- |
|   | [CurrentDataValue](P_Spotfire_Dxp_Data_DataValueCursor_CurrentDataValue.md) | Gets the data value. |
|   | [IsCurrentValueValid](P_Spotfire_Dxp_Data_DataValueCursor_IsCurrentValueValid.md) | Gets a value indicating whether the current value is valid or not. |
Top
## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | [Create(DataColumn)](M_Spotfire_Dxp_Data_DataValueCursor_Create.md) | Creates a non-generic value cursor for a given column. |
|   | [CreateT(IDataColumn)](M_Spotfire_Dxp_Data_DataValueCursor_Create__1.md) | Creates a generic value cursor for a given column. |
|   | [CreateT(IDataColumn, Boolean)](M_Spotfire_Dxp_Data_DataValueCursor_Create__1_1.md) | Creates a generic value cursor for a given column. |
|   | [CreateFormatted(IDataColumn)](M_Spotfire_Dxp_Data_DataValueCursor_CreateFormatted.md) | Creates a value cursor for the formatted values of a given column. |
|   | [CreateFormatted(IDataColumn, IDataFormatter)](M_Spotfire_Dxp_Data_DataValueCursor_CreateFormatted_1.md) | Creates a value cursor for the formatted values of a given column. |
|   | [CreateMutableCursor](M_Spotfire_Dxp_Data_DataValueCursor_CreateMutableCursor.md) | Creates a mutable DataValueCursor of the given dataType. |
|   | [CreateNumeric(IDataColumn)](M_Spotfire_Dxp_Data_DataValueCursor_CreateNumeric.md) | Creates a value cursor for the numeric values of a given column. |
|   | [CreateNumeric(IDataColumn, Boolean)](M_Spotfire_Dxp_Data_DataValueCursor_CreateNumeric_1.md) | Creates a value cursor for the numeric values of a given column. |
|   | [CreateTime](M_Spotfire_Dxp_Data_DataValueCursor_CreateTime.md) | Creates a value cursor for DateTime values of a given column. |
|   | [CreateTransformedTOutput, TInput](M_Spotfire_Dxp_Data_DataValueCursor_CreateTransformed__2.md) | Creates a transforming value cursor for a given column. |
|   | Equals | Determines whether the specified Object is equal to the current Object.(Inherited fromObject.) |
|   | Finalize | Allows an object to try to free resources and perform other cleanup operations before it is reclaimed by garbage collection.(Inherited fromObject.) |
|   | GetHashCode | Serves as a hash function for a particular type.(Inherited fromObject.) |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | MemberwiseClone | Creates a shallow copy of the current Object.(Inherited fromObject.) |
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