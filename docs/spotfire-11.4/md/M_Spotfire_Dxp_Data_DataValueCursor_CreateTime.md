# DataValueCursorCreateTime Method

| DataValueCursorCreateTime Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Creates a value cursor for DateTime values of a given column.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
public static DataValueCursor<DateTime> CreateTime( IDataColumn column )
```

##### Parameters
columnType:[Spotfire.Dxp.DataIDataColumn](T_Spotfire_Dxp_Data_IDataColumn.md)The column.
##### Return Value
Type:[DataValueCursor](T_Spotfire_Dxp_Data_DataValueCursor_1.md)DateTimeA value cursor.
## Exceptions

---

| Exception | Condition |
| --- | --- |
| ArgumentException | Thrown if the column is not of type Time, DateTime or Date. |
| InvalidOperationException | Thrown if the column is a hierarchy column. |

## Version Information

---

##### 
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[DataValueCursor Class](T_Spotfire_Dxp_Data_DataValueCursor.md)[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)