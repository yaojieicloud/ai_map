# DataValueCursor Class

| DataValueCursor Class | Spotfire 15.1 API Reference |
| --- | --- |
Non-generic cursor class for efficient enumeration of data values.
## Inheritance Hierarchy

---
SystemObjectSpotfire.Dxp.DataDataValueCursor[Spotfire.Dxp.DataDataValueCursorT](T_Spotfire_Dxp_Data_DataValueCursor_1.md)Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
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
|   | Equals | Determines whether the specified object is equal to the current object.(Inherited fromObject.) |
|   | Finalize | Allows an object to try to free resources and perform other cleanup operations before it is reclaimed by garbage collection.(Inherited fromObject.) |
|   | GetHashCode | Serves as the default hash function.(Inherited fromObject.) |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | MemberwiseClone | Creates a shallow copy of the current Object.(Inherited fromObject.) |
|   | ToString | Returns a string that represents the current object.(Inherited fromObject.) |
Top
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)