# DataValueCursorCreateNumeric Method (IDataColumn, Boolean)

| DataValueCursorCreateNumeric Method (IDataColumn, Boolean) | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Creates a value cursor for the numeric values of a given column.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
public static DataValueCursor<double> CreateNumeric( IDataColumn column, bool checkValidity )
```

##### Parameters
columnType:[Spotfire.Dxp.DataIDataColumn](T_Spotfire_Dxp_Data_IDataColumn.md)The column.checkValidityType:SystemBooleanTrue if a check for validity should be performed.
##### Return Value
Type:[DataValueCursor](T_Spotfire_Dxp_Data_DataValueCursor_1.md)DoubleA value cursor.
## Version Information

---

##### 
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[DataValueCursor Class](T_Spotfire_Dxp_Data_DataValueCursor.md)CreateNumeric Overload[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)