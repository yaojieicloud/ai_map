# DataRowReaderColumn Constructor (String, DataType, DataColumnProperties, DataValueCursor)

| DataRowReaderColumn Constructor (String, DataType, DataColumnProperties, DataValueCursor) | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Create a new column for a[DataRowReader](T_Spotfire_Dxp_Data_DataRowReader.md).Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public DataRowReaderColumn( string name, DataType dataType, DataColumnProperties properties, DataValueCursor cursor )
```

##### Parameters
nameType:SystemStringThe name of the column.dataTypeType:[Spotfire.Dxp.DataDataType](T_Spotfire_Dxp_Data_DataType.md)The data type of the column.propertiesType:[Spotfire.Dxp.DataDataColumnProperties](T_Spotfire_Dxp_Data_DataColumnProperties.md)The column propertiescursorType:[Spotfire.Dxp.DataDataValueCursor](T_Spotfire_Dxp_Data_DataValueCursor.md)The[DataValueCursor](T_Spotfire_Dxp_Data_DataValueCursor.md)that defines the column values.
## Exceptions

---

| Exception | Condition |
| --- | --- |
| ArgumentNullException | Thrown if thenameis null. |
| ArgumentNullException | Thrown if thedataTypeis null. |
| ArgumentNullException | Thrown if thepropertiesis null. |
| ArgumentNullException | Thrown if thecursoris null. |
| ArgumentException | Thrown if thenameis the empty string. |

## Remarks

---
Implementors typically use the[CreateMutableCursor(DataType)](M_Spotfire_Dxp_Data_DataValueCursor_CreateMutableCursor.md)factory method

            to create the[DataValueCursor](T_Spotfire_Dxp_Data_DataValueCursor.md).
## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[DataRowReaderColumn Class](T_Spotfire_Dxp_Data_DataRowReaderColumn.md)DataRowReaderColumn Overload[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)