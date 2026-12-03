# DataValueCursorCreateMutableCursor Method

| DataValueCursorCreateMutableCursor Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Creates a mutable[DataValueCursor](T_Spotfire_Dxp_Data_DataValueCursor.md)of the givendataType.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[DataValueCursor Class](T_Spotfire_Dxp_Data_DataValueCursor.md)[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)