# MutableValueCursorT Class

| MutableValueCursorT Class | Spotfire 15.1 API Reference |
| --- | --- |
A generic mutable cursor class that should be used when reading data from a[DataRowReader](T_Spotfire_Dxp_Data_DataRowReader.md).
## Inheritance Hierarchy

---
SystemObject[Spotfire.Dxp.DataDataValueCursor](T_Spotfire_Dxp_Data_DataValueCursor.md)[Spotfire.Dxp.DataDataValueCursor](T_Spotfire_Dxp_Data_DataValueCursor_1.md)TSpotfire.Dxp.DataMutableValueCursorTNamespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public sealed class MutableValueCursor<T> : DataValueCursor<T>
```

##### Type Parameters
TThe result type.
The MutableValueCursorT type exposes the following members.

## Properties

---

|   | Name | Description |
| --- | --- | --- |
|   | [MutableDataValue](P_Spotfire_Dxp_Data_MutableValueCursor_1_MutableDataValue.md) | Gets the mutable data value that should be modified to set the new value of the cursor. |
Top
## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | Equals | Determines whether the specified object is equal to the current object.(Inherited fromObject.) |
|   | GetHashCode | Serves as the default hash function.(Inherited fromObject.) |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | ToString | Returns a string that represents the current object.(Inherited fromObject.) |
Top
## Remarks

---
This class is mutable in the sense that the[DataValueT](T_Spotfire_Dxp_Data_DataValue_1.md)that[MutableDataValue](P_Spotfire_Dxp_Data_MutableValueCursor_1_MutableDataValue.md)property 

            returns should be modified to set the new value of the cursor.
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)