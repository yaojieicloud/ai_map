# DataTypeCreateCultureSpecificFormatter Method

| DataTypeCreateCultureSpecificFormatter Method | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Creates a culture specific formatter for this data type.
A formatter may configured by casting it to the corresponding formatter class. For numeric types (DataType.Integer, DataType.Long and DataType.Real) the formatter class is NumberFormatter. For date/time types (DataType.Date, DataType.Time and DataType.DateTime it is DateTimeFormatter. The formatter class for DataType.String is StringFormatter.
Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public IDataFormatter CreateCultureSpecificFormatter( CultureInfo cultureInfo )
```

##### Parameters
cultureInfoType:System.GlobalizationCultureInfoThe culture information for this formatter.
##### Return Value
Type:[IDataFormatter](T_Spotfire_Dxp_Data_Formatters_IDataFormatter.md)A formatter.
## Remarks

---
Formatters created with this method will always have a fixed culture. Use[CreateLocalizedFormatter](M_Spotfire_Dxp_Data_DataType_CreateLocalizedFormatter.md)instead, when the formatting should be 

            dynamically adapted to the culture of the current thread.
## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[DataType Class](T_Spotfire_Dxp_Data_DataType.md)[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)