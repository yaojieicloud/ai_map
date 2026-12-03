# DataValueCursorCreateMutableCursor Method

| DataValueCursorCreateMutableCursor Method | Spotfire 15.1 API Reference |
| --- | --- |
Creates a mutable[DataValueCursor](T_Spotfire_Dxp_Data_DataValueCursor.md)of the givendataType.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public static DataValueCursor CreateMutableCursor( DataType dataType )
```

##### Parameters
dataTypeType:[Spotfire.Dxp.DataDataType](T_Spotfire_Dxp_Data_DataType.md)The data type of the value that the cursor should return.
##### Return Value
Type:[DataValueCursor](T_Spotfire_Dxp_Data_DataValueCursor.md)A mutable value cursor.
## Remarks

---
To be able to modify the value in the returned[DataValueCursor](T_Spotfire_Dxp_Data_DataValueCursor.md)it must be cast to the[MutableValueCursorT](T_Spotfire_Dxp_Data_MutableValueCursor_1.md)type of the appropriate type. The[DataValue](T_Spotfire_Dxp_Data_DataValue.md)can then

            be modified by using the[MutableDataValue](P_Spotfire_Dxp_Data_MutableValueCursor_1_MutableDataValue.md)property.
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[DataValueCursor Class](T_Spotfire_Dxp_Data_DataValueCursor.md)[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)