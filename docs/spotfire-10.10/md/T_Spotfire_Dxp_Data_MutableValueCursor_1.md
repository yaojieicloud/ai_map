# MutableValueCursorT Class

| MutableValueCursorT Class | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
A generic mutable cursor class that should be used when reading data from a[DataRowReader](T_Spotfire_Dxp_Data_DataRowReader.md).
## Inheritance Hierarchy

---
SystemObject[Spotfire.Dxp.DataDataValueCursor](T_Spotfire_Dxp_Data_DataValueCursor.md)[Spotfire.Dxp.DataDataValueCursor](T_Spotfire_Dxp_Data_DataValueCursor_1.md)TSpotfire.Dxp.DataMutableValueCursorTNamespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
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
|   | Equals | Determines whether the specified Object is equal to the current Object.(Inherited fromObject.) |
|   | GetHashCode | Serves as a hash function for a particular type.(Inherited fromObject.) |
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
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)