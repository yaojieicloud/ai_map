# DataValueCursorCreateMutableCursor Method

| DataValueCursorCreateMutableCursor Method | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Creates a mutable[DataValueCursor](T_Spotfire_Dxp_Data_DataValueCursor.md)of the givendataType.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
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
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[DataValueCursor Class](T_Spotfire_Dxp_Data_DataValueCursor.md)[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)