# DataValueCursorT Class

| DataValueCursorT Class | Spotfire 15.1 API Reference |
| --- | --- |
Generic cursor class for efficient enumeration of data values.
## Inheritance Hierarchy

---
SystemObject[Spotfire.Dxp.DataDataValueCursor](T_Spotfire_Dxp_Data_DataValueCursor.md)Spotfire.Dxp.DataDataValueCursorT[Spotfire.Dxp.DataMutableValueCursorT](T_Spotfire_Dxp_Data_MutableValueCursor_1.md)Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public abstract class DataValueCursor<T> : DataValueCursor
```

##### Type Parameters
TThe type of the value returned by the cursor.
The DataValueCursorT type exposes the following members.

## Properties

---

|   | Name | Description |
| --- | --- | --- |
|   | [CurrentDataValue](P_Spotfire_Dxp_Data_DataValueCursor_CurrentDataValue.md) | Gets the data value.(Inherited from[DataValueCursor](T_Spotfire_Dxp_Data_DataValueCursor.md).) |
|   | [CurrentValue](P_Spotfire_Dxp_Data_DataValueCursor_1_CurrentValue.md) | Gets the current value. |
|   | [IsCurrentValueValid](P_Spotfire_Dxp_Data_DataValueCursor_1_IsCurrentValueValid.md) | Gets a value indicating whether the current value is valid; otherwise, false.(Overrides[DataValueCursorIsCurrentValueValid](P_Spotfire_Dxp_Data_DataValueCursor_IsCurrentValueValid.md).) |
Top
## Methods

---

|   | Name | Description |
| --- | --- | --- |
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