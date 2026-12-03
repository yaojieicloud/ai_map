# DataValueCursorT Class

| DataValueCursorT Class | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Generic cursor class for efficient enumeration of data values.
## Inheritance Hierarchy

---
SystemObject[Spotfire.Dxp.DataDataValueCursor](T_Spotfire_Dxp_Data_DataValueCursor.md)Spotfire.Dxp.DataDataValueCursorT[Spotfire.Dxp.DataMutableValueCursorT](T_Spotfire_Dxp_Data_MutableValueCursor_1.md)Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)