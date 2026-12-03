# DataTypeCreateCultureSpecificFormatter Method (String)

| DataTypeCreateCultureSpecificFormatter Method (String) | Spotfire 15.1 API Reference |
| --- | --- |
Creates a culture specific formatter for this data type.
A formatter may configured by casting it to the corresponding formatter class. For numeric types (DataType.Integer, DataType.Long and DataType.Real) the formatter class is NumberFormatter. For date/time types (DataType.Date, DataType.Time and DataType.DateTime it is DateTimeFormatter. The formatter class for DataType.String is StringFormatter.
Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public DataFormatterBase CreateCultureSpecificFormatter( string cultureName )
```

##### Parameters
cultureNameType:SystemStringThe name of the culture for this formatter.
##### Return Value
Type:[DataFormatterBase](T_Spotfire_Dxp_Data_Formatters_DataFormatterBase.md)A formatter.
## Remarks

---
Formatters created with this method will always have a fixed culture. Use[CreateLocalizedFormatter](M_Spotfire_Dxp_Data_DataType_CreateLocalizedFormatter.md)instead, when the formatting should be 

            dynamically adapted to the culture of the current thread.
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[DataType Class](T_Spotfire_Dxp_Data_DataType.md)CreateCultureSpecificFormatter Overload[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)